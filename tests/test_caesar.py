import unittest
from text_algorithms.caesar import caesar


class CaesarTest(unittest.TestCase):
    def test_roundtrip(self):
        encrypted = list(caesar('Hola, Mundo!', '3'))[-1]['output']
        self.assertEqual(encrypted, 'Krod, Pxqgr!')
        self.assertEqual(list(caesar(encrypted, '-3'))[-1]['output'], 'Hola, Mundo!')

    def test_invalid_key(self):
        self.assertIn('numero', list(caesar('abc', 'a'))[-1]['message'])
