import unittest
from text_algorithms.kmp import kmp


class TextSearchTest(unittest.TestCase):
    def test_overlapping_matches(self):
        self.assertEqual(list(kmp('ABABABA', 'ABA'))[-1]['matches'], [0, 2, 4])
        self.assertEqual(list(kmp('hola', 'xyz'))[-1]['matches'], [])
        self.assertEqual(list(kmp('', 'a'))[-1]['matches'], [])
