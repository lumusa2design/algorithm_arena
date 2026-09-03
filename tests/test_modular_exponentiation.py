import unittest
from numeric.modular_exponentiation import modular_exponentiation


class ModularExponentiationTest(unittest.TestCase):
    def test_examples(self):
        for base, exponent, modulus in ((2, 10, 7), (0, 0, 5), (9, 8, 1)):
            self.assertEqual(list(modular_exponentiation(base, exponent, modulus))[-1]['result'], pow(base, exponent, modulus))
        self.assertIsNone(list(modular_exponentiation(2, 3, 0))[-1]['result'])
