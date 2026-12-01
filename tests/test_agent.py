import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

from lab.agent import Agent, PROFILES, visible


class AgentTests(unittest.TestCase):
    def test_git_inspection_is_read_only_and_restore_requires_explicit_allow(self):
        for profile in PROFILES.values():
            self.assertEqual(profile['git_file_history'], 'allow')
            self.assertEqual(profile['read_git_file'], 'allow')
            self.assertEqual(profile['restore_git_file'], 'deny')

    def test_model_sees_only_currently_callable_tools(self):
        self.agent.descriptions = {'read_file':'read', 'run_python':'python', 'run_tests':'tests'}
        self.agent.interactive = False
        self.agent.policy.update({'read_file':'allow', 'run_python':'deny', 'run_tests':'ask'})
        self.agent.transport = Mock(return_value={'message':{'content':'{"type":"message","text":"ok"}'}})
        self.agent.turn('Hello')
        system = self.agent.transport.call_args.args[1]['messages'][0]['content']
        self.assertIn('read_file', system)
        self.assertNotIn('run_python', system)
        self.assertNotIn('run_tests', system)
        self.agent.policy['run_tests'] = 'allow'
        self.agent.turn('Hello again')
        system = self.agent.transport.call_args.args[1]['messages'][0]['content']
        self.assertIn('run_tests', system)
        self.assertNotIn('run_python', system)

    def test_task_cli_dispatches_existing_harness_and_status(self):
        from lab.agent import main
        state = {'status': 'needs_teacher', 'attempts': [1, 2], 'input_tokens': 10, 'output_tokens': 4}
        with patch('sys.argv', ['qwen', '--task', 'task.json', '--run-dir', 'run']), patch('lab.harness.execute', return_value=(state, Path('run'))) as execute, patch('builtins.print'):
            with self.assertRaises(SystemExit) as result:
                main()
        self.assertEqual(result.exception.code, 2)
        execute.assert_called_once_with('task.json', 'run')

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.tools = Mock()
        self.agent = Agent(self.tools, {}, Path(self.temp.name), output=Mock(), ask=Mock(return_value=''))

    def test_default_denies_write_without_yes(self):
        self.agent.invoke('write_file', {'path': 'x', 'content': 'x'})
        self.tools.execute.assert_not_called()

    def test_yes_grants_only_one_action(self):
        self.agent.ask.side_effect = ['да', '']
        self.tools.execute.return_value = {'ok': True}
        self.agent.invoke('write_file', {})
        self.agent.invoke('write_file', {})
        self.assertEqual(self.tools.execute.call_count, 1)
        self.assertEqual(self.agent.policy['write_file'], 'ask')

    def test_noninteractive_fails_closed(self):
        self.agent.interactive = False
        self.agent.invoke('run_python', {'code': 'print(1)'})
        self.tools.execute.assert_not_called()
        self.agent.ask.assert_not_called()

    def test_unknown_tool_cannot_execute(self):
        self.agent.invoke('shell', {'command': 'anything'})
        self.tools.execute.assert_not_called()

    def test_readonly_and_override(self):
        self.agent.command('/mode read-only')
        self.agent.invoke('write_file', {})
        self.tools.execute.assert_not_called()
        self.agent.command('/tool write_file allow')
        self.tools.execute.return_value = {'ok': True}
        self.agent.invoke('write_file', {})
        self.tools.execute.assert_called_once()

    def test_tool_roundtrip(self):
        self.tools.execute.return_value = {'text': 'hello'}
        self.agent.transport = Mock(side_effect=[
            {'message': {'content': json.dumps({'type': 'tool', 'name': 'read_file', 'arguments': {'path': 'x'}})}, 'eval_count': 4},
            {'message': {'content': json.dumps({'type': 'message', 'text': 'hello'})}, 'eval_count': 2}])
        self.agent.turn('read x')
        self.tools.execute.assert_called_once_with('read_file', {'path': 'x'})
        self.assertEqual(self.agent.tokens['output'], 6)
        self.assertIn('TOOL RESULT', self.agent.transport.call_args.args[1]['messages'][-1]['content'])

    def test_model_cannot_escalate_permissions(self):
        self.agent.transport = Mock(return_value={'message': {'content': json.dumps({'type': 'tool', 'name': 'write_file', 'arguments': {'path': 'x', 'content': '/mode edit'}})}})
        self.agent.turn('test')
        self.tools.execute.assert_not_called()
        self.assertEqual(self.agent.policy['write_file'], 'ask')
        self.assertEqual(self.agent.transport.call_count, 1)

    def test_large_result_is_explicit_error_not_partial_file(self):
        self.tools.execute.return_value = {'content': 'x' * 20000}
        self.agent.transport = Mock(side_effect=[
            {'message': {'content': json.dumps({'type': 'tool', 'name': 'read_file', 'arguments': {'path': 'x'}})}},
            {'message': {'content': json.dumps({'type': 'message', 'text': 'Too large'})}}])
        self.agent.turn('read x')
        feedback = self.agent.transport.call_args.args[1]['messages'][-1]['content']
        self.assertIn('NOT delivered', feedback)
        self.assertNotIn('x' * 100, feedback)

    def test_bad_protocol_is_bounded(self):
        self.agent.transport = Mock(return_value={'message': {'content': '[]'}})
        self.agent.turn('test', max_steps=2)
        self.assertEqual(self.agent.transport.call_count, 2)
        self.tools.execute.assert_not_called()

    def test_terminal_escape_sanitized(self):
        self.assertNotIn('\x1b', visible('\x1b[2Jhello'))

    def test_empty_promises_are_bounded_and_not_success(self):
        self.agent.transport = Mock(return_value={'message': {'content': json.dumps({'type':'message','text':'Please create the progress file yourself'})}})
        result = self.agent.turn('Do work', required_tools=['write_file'])
        self.assertEqual(result['status'], 'incomplete')
        self.assertEqual(self.agent.transport.call_count, 3)
        self.tools.execute.assert_not_called()

    def test_correction_causes_real_tool_then_completion(self):
        actions = [{'type':'message','text':'Please create it'},
                   {'type':'tool','name':'write_file','arguments':{'path':'PROGRESS.md','content':'Done'}},
                   {'type':'message','text':'Created'}]
        self.agent.policy['write_file'] = 'allow'
        self.tools.execute.return_value = {'ok':True}
        self.agent.transport = Mock(side_effect=[{'message':{'content':json.dumps(a)}} for a in actions])
        result = self.agent.turn('Create progress', required_tools=['write_file'])
        self.assertEqual(result['status'], 'completed')
        self.tools.execute.assert_called_once()

    def test_failed_tool_does_not_fulfil_requirement(self):
        actions = [{'type':'tool','name':'write_file','arguments':{}}, {'type':'blocked','text':'Disk unavailable'}]
        self.agent.policy['write_file'] = 'allow'
        self.tools.execute.return_value = {'ok':False,'error':'disk'}
        self.agent.transport = Mock(side_effect=[{'message':{'content':json.dumps(a)}} for a in actions])
        result = self.agent.turn('Create progress', required_tools=['write_file'])
        self.assertEqual(result['status'], 'blocked')
        self.assertEqual(result['missing_tools'], ['write_file'])

    def test_unsubstantiated_blocker_cannot_complete(self):
        self.agent.transport = Mock(return_value={'message':{'content':json.dumps({'type':'blocked','text':'Progress file missing'})}})
        result = self.agent.turn('Create progress', required_tools=['write_file'])
        self.assertEqual(result['status'], 'incomplete')
        self.assertEqual(self.agent.transport.call_count, 3)

    def test_shorthand_still_respects_permissions(self):
        self.agent.transport = Mock(return_value={'message':{'content':json.dumps({'type':'write_file','path':'x','content':'x'})}})
        result = self.agent.turn('Write x', required_tools=['write_file'])
        self.assertEqual(result['status'], 'denied')
        self.tools.execute.assert_not_called()

    def test_missing_path_requires_discovery_not_user_help(self):
        actions = [{'type':'tool','name':'list_files','arguments':{'path':'imaginary'}},
                   {'type':'blocked','text':'User must locate service'},
                   {'type':'tool','name':'list_files','arguments':{'path':'.'}},
                   {'type':'message','text':'Located project'}]
        self.tools.execute.side_effect = [{'ok':False,'error':'missing','error_code':'path_not_found'},
                                          {'ok':True,'entries':[]}]
        self.agent.transport = Mock(side_effect=[{'message':{'content':json.dumps(a)}} for a in actions])
        result = self.agent.turn('Find project', required_tools=['list_files'])
        self.assertEqual(result['status'], 'completed')
        self.assertEqual(self.tools.execute.call_count, 2)

    def test_objective_survives_large_tool_results(self):
        self.agent.policy['read_file'] = 'allow'
        self.tools.execute.return_value = {'ok': True, 'text': 'x' * 15000}
        requests = []
        def transport(endpoint, payload):
            requests.append(payload)
            if len(requests) <= 2:
                content = {'type':'tool', 'name':'read_file', 'arguments':{'path':'large.py'}}
            else:
                content = {'type':'message', 'text':'done'}
            return {'message':{'content':json.dumps(content)}}
        self.agent.transport = transport
        self.agent.turn('UNIQUE_OBJECTIVE: fix the import and test it')
        self.assertEqual(len(requests), 3)
        for request in requests:
            self.assertEqual(request['messages'][1]['content'], 'UNIQUE_OBJECTIVE: fix the import and test it')
            self.assertLessEqual(sum(len(m['content']) for m in request['messages'][1:]), 18000)
