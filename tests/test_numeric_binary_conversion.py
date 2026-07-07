import unittest
from numeric.binary_conversion import binary_conversion

class TestNumeric(unittest.TestCase):
    def test_result(self):
        self.assertEqual(list(binary_conversion(10, 0))[-1]['result'], '1010')
