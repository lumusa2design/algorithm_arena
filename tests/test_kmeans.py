import unittest
from numeric.kmeans import kmeans


class KMeansTest(unittest.TestCase):
    def test_clusters_and_invalid(self):
        result = list(kmeans(20, 7, 3))[-1]
        self.assertEqual(len(result['result']), 20)
        self.assertTrue(all(0 <= group < 3 for group in result['result']))
        self.assertEqual(result, list(kmeans(20, 7, 3))[-1])
        self.assertIsNone(list(kmeans(2, 0, 3))[-1]['result'])
