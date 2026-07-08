import unittest
from numeric.sieve import sieve

class TestNumeric(unittest.TestCase):
    def test_result(self):
        self.assertEqual(list(sieve(10, 0))[-1]['result'], [2, 3, 5, 7])
