import unittest
from graphs.floyd_warshall import floyd_warshall


class FloydWarshallTest(unittest.TestCase):
    def test_all_pairs_and_unreachable(self):
        graph = {0: [(1, 2), (2, 8)], 1: [(2, 3)], 2: [], 3: []}
        result = list(floyd_warshall(graph, 0))[-1]
        self.assertEqual(result['matrix'][0][2], 5)
        self.assertEqual(result['prev'][2], 1)
        self.assertEqual(result['dist'][3], float('inf'))

    def test_negative_cycle(self):
        graph = {0: [(1, 1)], 1: [(2, -3)], 2: [(1, 1)], 3: []}
        self.assertEqual(list(floyd_warshall(graph, 0))[-1]['action'], 'negative_cycle')
        self.assertEqual(list(floyd_warshall(graph, 3))[-1]['action'], 'complete')
