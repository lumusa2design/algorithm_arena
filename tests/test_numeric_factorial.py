import unittest
from numeric.factorial import factorial

class TestNumeric(unittest.TestCase):
    def test_result(self):
        self.assertEqual(list(factorial(5, 0))[-1]['result'], 120)
