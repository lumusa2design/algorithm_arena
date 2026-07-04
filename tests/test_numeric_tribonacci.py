import unittest
from numeric.tribonacci import tribonacci

class TestNumeric(unittest.TestCase):
    def test_result(self):
        self.assertEqual(list(tribonacci(6, 0))[-1]['result'], 7)
