import unittest
from numeric.limited_change import limited_change


class LimitedChangeTest(unittest.TestCase):
    def test_limit_and_remainder(self):
        result = list(limited_change(8, 1))[-1]
        self.assertEqual(result['result'], [5, 2, 1])
        self.assertEqual(result['remaining'], 0)
        self.assertEqual(list(limited_change(8, 0))[-1]['remaining'], 8)
