import unittest
from numeric.euclid import euclid

class TestNumeric(unittest.TestCase):
    def test_result(self):
        self.assertEqual(list(euclid(24, 18))[-1]['result'], 6)
