import unittest
from text_algorithms.kmp import kmp
from text_algorithms.rabin_karp import rabin_karp
from text_algorithms.boyer_moore import boyer_moore


class TextSearchTest(unittest.TestCase):
    def test_overlapping_matches(self):
        self.assertEqual(list(kmp('ABABABA', 'ABA'))[-1]['matches'], [0, 2, 4])
        self.assertEqual(list(kmp('hola', 'xyz'))[-1]['matches'], [])
        self.assertEqual(list(kmp('', 'a'))[-1]['matches'], [])

    def test_rabin_karp_collisions_and_overlaps(self):
        self.assertEqual(list(rabin_karp('ABABABA', 'ABA'))[-1]['matches'], [0, 2, 4])
        self.assertEqual(list(rabin_karp('hola', 'xyz'))[-1]['matches'], [])
        self.assertEqual(list(rabin_karp('', 'a'))[-1]['matches'], [])
        self.assertEqual(list(rabin_karp('A', chr(ord('A') + 101)))[-1]['matches'], [])

    def test_boyer_moore(self):
        self.assertEqual(list(boyer_moore('ABABABA', 'ABA'))[-1]['matches'], [0, 2, 4])
        self.assertEqual(list(boyer_moore('hola', 'xyz'))[-1]['matches'], [])
        self.assertEqual(list(boyer_moore('', 'a'))[-1]['matches'], [])
