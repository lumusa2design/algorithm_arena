import unittest
from text_algorithms.levenshtein import levenshtein


class LevenshteinTest(unittest.TestCase):
    def test_distance(self):
        self.assertEqual(list(levenshtein('kitten', 'sitting'))[-1]['result'], 3)
        self.assertEqual(list(levenshtein('', 'abc'))[-1]['result'], 3)
        self.assertEqual(list(levenshtein('abc', ''))[-1]['result'], 3)
        self.assertEqual(list(levenshtein('hola', 'hola'))[-1]['result'], 0)
