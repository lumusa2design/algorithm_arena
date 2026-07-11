import unittest
from text_algorithms.rot13 import rot13


class Rot13Test(unittest.TestCase):
    def test_roundtrip(self):
        original = 'Hola, Mundo! 123'
        encoded = list(rot13(original))[-1]['output']
        self.assertEqual(encoded, 'Ubyn, Zhaqb! 123')
        self.assertEqual(list(rot13(encoded))[-1]['output'], original)
