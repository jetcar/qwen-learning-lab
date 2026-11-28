import unittest
from lab.diagnostics import interface_prompt, explain_failure


class DiagnosticTests(unittest.TestCase):
    def setUp(self):
        self.interfaces = [{'name': 'contracts.py', 'module': 'contracts', 'contract': 'def label(x: str) -> str'}]

    def test_interface_explicitly_separates_runtime_and_reference(self):
        text = interface_prompt(self.interfaces[0])
        self.assertIn('Do not import it', text)
        self.assertIn('NOT mounted', text)
        self.assertIn('def label', text)

    def test_missing_interface_hint_preserves_raw_failure(self):
        raw = 'Traceback:\n  File "/candidate/solution.py", line 2\nModuleNotFoundError: No module named \'contracts\'\n'
        result = {'passed': False, 'output': raw}
        updated = explain_failure(result, self.interfaces, 'solution.py')
        self.assertEqual(updated['output'], raw)
        self.assertNotIn('repair_hint', result)
        self.assertIn('reference-only', updated['repair_hint'])
        self.assertIn('/candidate/solution.py:2', updated['repair_hint'])

    def test_undefined_name_is_not_blindly_removed(self):
        result = explain_failure({'passed': False, 'output': "NameError: name 'Callable' is not defined"}, [], 'solution.py')
        self.assertIn('If it is only a type annotation', result['repair_hint'])

    def test_unknown_package_not_misrepresented_as_interface(self):
        result = explain_failure({'passed': False, 'output': "ModuleNotFoundError: No module named 'other'"}, self.interfaces, 'x.py')
        self.assertNotIn('reference-only', result['repair_hint'])

    def test_passes_infrastructure_and_unrelated_errors_unchanged(self):
        for result in [{'passed': True, 'output': "NameError: name 'x' is not defined"},
                       {'passed': False, 'blocked': True, 'output': 'docker failed'},
                       {'passed': False, 'output': 'AssertionError: 3 != 4'}]:
            self.assertIs(explain_failure(result, self.interfaces, 'x.py'), result)
