import unittest
from sorting.stalin_sort import stalin_sort


class StalinSortTest(unittest.TestCase):
    def test_discards_out_of_order(self):
        values = [3, 1, 4, 2, 4]
        events = list(stalin_sort(values))
        self.assertEqual(values, [3, 4, 4])
        self.assertTrue(any(event[0] == 'remove' for event in events))
        self.assertEqual(list(stalin_sort([])), [])
