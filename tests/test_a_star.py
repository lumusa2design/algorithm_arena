import unittest
from graphs.a_star import a_star


class AStarTest(unittest.TestCase):
    def test_shortest_path_and_unreachable(self):
        graph = {0: [(1, 2), (2, 1)], 1: [(0, 2), (2, 1)],
                 2: [(0, 1), (1, 1)], 3: []}
        positions = {0: (0, 0), 1: (1, 0), 2: (0, 1), 3: (3, 3)}
        result = list(a_star(graph, 0, 1, positions))[-1]
        self.assertEqual(result['dist'][1], 2)
        self.assertEqual(list(a_star(graph, 0, 3, positions))[-1]['dist'][3], float('inf'))

    def test_negative_edges_rejected(self):
        with self.assertRaises(ValueError):
            list(a_star({0: [(1, -1)], 1: []}, 0, 1, {0: (0, 0), 1: (1, 0)}))
