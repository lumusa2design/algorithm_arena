import unittest
from graphs.bellman_ford import bellman_ford


class BellmanFordTest(unittest.TestCase):
    def test_shortest_paths_and_unreachable(self):
        graph = {0: [(1, 4), (2, 5)], 1: [(2, -2)], 2: [], 3: []}
        result = list(bellman_ford(graph, 0))[-1]
        self.assertEqual(result['action'], 'complete')
        self.assertEqual(result['dist'], {0: 0, 1: 4, 2: 2, 3: float('inf')})
        self.assertEqual(result['prev'][2], 1)

    def test_negative_cycle_reachable_and_disconnected(self):
        graph = {0: [(1, 1)], 1: [(2, -3)], 2: [(1, 1)], 3: []}
        self.assertEqual(list(bellman_ford(graph, 0))[-1]['action'], 'negative_cycle')
        self.assertEqual(list(bellman_ford(graph, 3))[-1]['action'], 'complete')
