import unittest
from numeric.lucas import lucas

class TestNumeric(unittest.TestCase):
    def test_result(self):
        self.assertEqual(list(lucas(8, 0))[-1]['result'], 47)
