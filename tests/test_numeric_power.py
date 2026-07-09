import unittest
from numeric.power import power

class TestNumeric(unittest.TestCase):
    def test_result(self):
        self.assertEqual(list(power(3, 4))[-1]['result'], 81)
