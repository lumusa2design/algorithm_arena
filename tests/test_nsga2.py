import unittest
from numeric.nsga2_selection import nondominated_fronts, nsga2_selection


class NSGA2Test(unittest.TestCase):
    def test_fronts_and_selection(self):
        self.assertEqual(nondominated_fronts([(0, 2), (1, 1), (2, 0), (2, 2)]), [[0, 1, 2], [3]])
        result = list(nsga2_selection(12, 3, 5))[-1]
        self.assertEqual(len(result['result']), 5)
        self.assertEqual(len(set(result['result'])), 5)
        self.assertIsNone(list(nsga2_selection(1, 3, 5))[-1]['result'])
