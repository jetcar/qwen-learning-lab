"""Synthetic bank-shaped contracts; no customer data or production integration."""
import copy
import unittest
from solution import stable_unique_transactions


class Contract(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(stable_unique_transactions([]), [])

    def test_nonadjacent_and_first(self):
        rows = [{'id': 'a', 'amount': 2}, {'id': 'b', 'amount': 3}, {'id': 'a', 'amount': 7}]
        self.assertEqual(stable_unique_transactions(rows), rows[:2])

    def test_does_not_mutate(self):
        rows = [{'id': 'x', 'tags': ['one']}, {'id': 'x', 'tags': ['two']}]
        before = copy.deepcopy(rows)
        result = stable_unique_transactions(rows)
        self.assertEqual(rows, before)
        self.assertIsNot(result, rows)

    def test_multiple_duplicates(self):
        rows = [{'id': x} for x in ['c', 'c', 'a', 'b', 'a', 'c', 'b', 'z']]
        self.assertEqual([x['id'] for x in stable_unique_transactions(rows)], ['c', 'a', 'b', 'z'])
