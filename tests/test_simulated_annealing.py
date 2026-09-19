import unittest
from numeric.simulated_annealing import simulated_annealing


class AnnealingTest(unittest.TestCase):
    def test_seed_and_best(self):
        steps = list(simulated_annealing(30, 7))
        self.assertEqual(steps, list(simulated_annealing(30, 7)))
        history = steps[-1]['values']
        self.assertEqual((steps[-1]['result'] - 7) ** 2, min((x - 7) ** 2 for x in history))
