import unittest
from text_algorithms.anagram import anagram


class AnagramTest(unittest.TestCase):
    def test_examples(self):
        self.assertTrue(list(anagram('Roma', 'amor'))[-1]['result'])
        self.assertFalse(list(anagram('hola', 'ola'))[-1]['result'])
        self.assertTrue(list(anagram('', ''))[-1]['result'])
