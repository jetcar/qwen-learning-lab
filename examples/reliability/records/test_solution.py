from types import SimpleNamespace
import unittest
from solution import total_posted


class Contract(unittest.TestCase):
    def test_mixed_and_negative(self):
        rows = [SimpleNamespace(amount_minor=125, is_posted=True),
                SimpleNamespace(amount_minor=900, is_posted=False),
                SimpleNamespace(amount_minor=-25, is_posted=True)]
        self.assertEqual(total_posted(rows), 100)
        self.assertEqual(rows[0].amount_minor, 125)

    def test_empty_and_pending(self):
        self.assertEqual(total_posted([]), 0)
        self.assertEqual(total_posted([SimpleNamespace(amount_minor=8, is_posted=False)]), 0)
