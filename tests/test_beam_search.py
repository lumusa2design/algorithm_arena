import unittest
from graphs.beam_search import beam_search


class BeamSearchTest(unittest.TestCase):
    def test_path_and_no_path(self):
        graph = {0: [(1, 1)], 1: [(0, 1), (2, 1)], 2: [(1, 1)], 3: []}
        positions = {0: (0, 0), 1: (1, 0), 2: (2, 0), 3: (3, 0)}
        self.assertEqual(list(beam_search(graph, 0, 2, positions))[-1]['path'], [0, 1, 2])
        self.assertEqual(list(beam_search(graph, 0, 3, positions))[-1]['action'], 'no_path')
        self.assertEqual(list(beam_search(graph, 0, 0, positions))[-1]['path'], [0])
