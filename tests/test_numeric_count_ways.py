import unittest
from numeric.count_ways import count_ways

class TestNumeric(unittest.TestCase):
    def test_result(self):
        self.assertEqual(list(count_ways(5, 0))[-1]['result'], 8)
