import io
import unittest
from unittest.mock import Mock, patch
from urllib.error import HTTPError
from lab.evaluate import request_json, ModelGenerationError


class TransportTests(unittest.TestCase):
    def test_repeat_limit_is_model_failure_not_service_failure(self):
        error = HTTPError('http://127.0.0.1:11434/api/chat', 500, 'error', {},
                          io.BytesIO(b'{"error":"prediction aborted, token repeat limit reached"}'))
        opener = Mock()
        opener.open.side_effect = error
        with patch('lab.evaluate.urllib.request.build_opener', return_value=opener):
            with self.assertRaises(ModelGenerationError):
                request_json('/api/chat', {})

    def test_http_failure_preserves_bounded_server_diagnostic(self):
        error = HTTPError('http://127.0.0.1:11434/api/chat', 500, 'Internal Server Error', {},
                          io.BytesIO(b'{"error":"runner failed"}' + b'x' * 5000))
        opener = Mock()
        opener.open.side_effect = error
        with patch('lab.evaluate.urllib.request.build_opener', return_value=opener):
            with self.assertRaises(RuntimeError) as result:
                request_json('/api/chat', {})
        self.assertIn('runner failed', str(result.exception))
        self.assertIn('HTTP 500', str(result.exception))
        self.assertLess(len(str(result.exception)), 4200)
