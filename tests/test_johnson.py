import unittest
from graphs.johnson import johnson
from graphs.floyd_warshall import floyd_warshall


class JohnsonTest(unittest.TestCase):
    def test_all_pairs_with_negative_edge(self):
        graph = {0: [(1, 4), (2, 5)], 1: [(2, -2)], 2: [], 3: []}
        result = list(johnson(graph, 0))[-1]
        expected = list(floyd_warshall(graph, 0))[-1]['matrix']
        self.assertEqual(result['matrix'], expected)
        self.assertEqual(result['prev'][2], 1)

    def test_negative_cycle(self):
        graph = {0: [(1, -2)], 1: [(0, 1)]}
        self.assertEqual(list(johnson(graph, 0))[-1]['action'], 'negative_cycle')
