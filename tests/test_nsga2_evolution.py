import unittest
from numeric.nsga2_evolution import nsga2_evolution


class NSGA2EvolutionTest(unittest.TestCase):
    def test_population_and_seed(self):
        result = list(nsga2_evolution(5, 7, 8))[-1]
        self.assertEqual(len(result['result']), 8)
        self.assertTrue(all(0 <= x <= 1 for x in result['result']))
        self.assertEqual(result, list(nsga2_evolution(5, 7, 8))[-1])
        self.assertIsNone(list(nsga2_evolution(1, 0, 1))[-1]['result'])
