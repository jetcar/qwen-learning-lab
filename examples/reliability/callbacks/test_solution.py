import unittest
from solution import save_records


class Contract(unittest.IsolatedAsyncioTestCase):
    async def test_order_and_sync_async_collaborators(self):
        seen = []
        def format_record(row):
            seen.append(('format', row['id']))
            return 'item:' + row['id']
        async def store_record(text):
            seen.append(('store', text))
            return len(seen)
        rows = [{'id': 'b'}, {'id': 'a'}]
        self.assertEqual(await save_records(rows, format_record, store_record), [2, 4])
        self.assertEqual(seen, [('format', 'b'), ('store', 'item:b'), ('format', 'a'), ('store', 'item:a')])
        self.assertEqual(rows, [{'id': 'b'}, {'id': 'a'}])

    async def test_empty(self):
        def forbidden(*args):
            raise AssertionError('No calls for empty input')
        self.assertEqual(await save_records([], forbidden, forbidden), [])
