import unittest
from text_algorithms.vigenere import vigenere


class VigenereTest(unittest.TestCase):
    def test_known_example(self):
        self.assertEqual(list(vigenere('ATTACK AT DAWN!', 'LEMON'))[-1]['output'], 'LXFOPV EF RNHR!')

    def test_empty_key(self):
        self.assertIn('clave', list(vigenere('ABC', ''))[-1]['message'].lower())
