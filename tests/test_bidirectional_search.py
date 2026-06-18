import unittest
from graphs.bidirectional_search import bidirectional_search


class BidirectionalSearchTest(unittest.TestCase):
    def test_shortest_path(self):
        graph = {0: [(1, 1), (2, 1)], 1: [(0, 1), (3, 1)],
                 2: [(0, 1)], 3: [(1, 1)], 4: []}
        self.assertEqual(list(bidirectional_search(graph, 0, 3))[-1]['path'], [0, 1, 3])
        self.assertEqual(list(bidirectional_search(graph, 0, 0))[-1]['path'], [0])
        self.assertEqual(list(bidirectional_search(graph, 0, 4))[-1]['action'], 'no_path')

    def test_missing_node(self):
        with self.assertRaises(ValueError):
            list(bidirectional_search({0: []}, 0, 1))
