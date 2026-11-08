import unittest
from genetic.mutation import mutation
from genetic.one_point_crossover import one_point_crossover
from genetic.two_point_crossover import two_point_crossover
from genetic.uniform_crossover import uniform_crossover
from genetic.tournament_selection import tournament_selection
from genetic.roulette_selection import roulette_selection
from genetic.elitism import elitism
from genetic.binary_genome import binary_genome
from genetic.real_genome import real_genome
from genetic.permutation_genome import permutation_genome
from genetic.dynamic_mutation import dynamic_mutation
from genetic.real_valued import real_valued


class MutationTest(unittest.TestCase):
    def test_seed_and_non_mutation_of_input(self):
        parent = [0, 1, 1, 0]
        result = list(mutation(parent, [], seed=7))[-1]['child']
        self.assertEqual(len(result), 4)
        self.assertEqual(parent, [0, 1, 1, 0])
        self.assertEqual(result, list(mutation(parent, [], seed=7))[-1]['child'])


class OnePointTest(unittest.TestCase):
    def test_crossover(self):
        child = list(one_point_crossover([0]*12, [1]*12, seed=7))[-1]['child']
        self.assertIn(0, child)
        self.assertIn(1, child)
        self.assertEqual(child, sorted(child))
        with self.assertRaises(ValueError):
            list(one_point_crossover([0], [1, 0]))


class TwoPointTest(unittest.TestCase):
    def test_middle_segment(self):
        child = list(two_point_crossover([0]*12, [1]*12, seed=7))[-1]['child']
        self.assertEqual(child[0], 0)
        self.assertEqual(child[-1], 0)
        self.assertIn(1, child)
        with self.assertRaises(ValueError):
            list(two_point_crossover([0], [1, 0]))


class UniformTest(unittest.TestCase):
    def test_seed_and_input(self):
        parent = [0]*12
        child = list(uniform_crossover(parent, [1]*12, seed=7))[-1]['child']
        self.assertIn(0, child)
        self.assertIn(1, child)
        self.assertEqual(parent, [0]*12)
        self.assertEqual(child, list(uniform_crossover(parent, [1]*12, seed=7))[-1]['child'])


class TournamentTest(unittest.TestCase):
    def test_selects_fittest(self):
        self.assertEqual(list(tournament_selection([1, 0, 0], [1, 1, 0]))[-1]['child'], [1, 1, 0])


class RouletteTest(unittest.TestCase):
    def test_zero_weight_and_determinism(self):
        self.assertEqual(list(roulette_selection([1, 1], [0, 0]))[-1]['child'], [1, 1])
        self.assertEqual(list(roulette_selection([0, 0], [1, 1]))[-1]['child'], [1, 1])
        self.assertEqual(list(roulette_selection([0], [0], 4)), list(roulette_selection([0], [0], 4)))


class ElitismTest(unittest.TestCase):
    def test_best_is_copied(self):
        a, b = [0, 0], [1, 0]
        winner = list(elitism(a, b))[-1]['child']
        self.assertEqual(winner, b)
        self.assertIsNot(winner, b)


class BinaryGenomeTest(unittest.TestCase):
    def test_representation(self):
        values = list(binary_genome([0]*12, [], 4))[-1]['child']
        self.assertEqual(len(values), 12)
        self.assertTrue(set(values) <= {0, 1})


class RealGenomeTest(unittest.TestCase):
    def test_representation(self):
        values = list(real_genome([0]*12, [], 4))[-1]['child']
        self.assertEqual(len(values), 12)
        self.assertTrue(all(0 <= value <= 1 for value in values))


class PermutationTest(unittest.TestCase):
    def test_representation(self):
        values = list(permutation_genome([0]*12, [], 4))[-1]['child']
        self.assertEqual(sorted(values), list(range(12)))


class DynamicMutationTest(unittest.TestCase):
    def test_steps_and_determinism(self):
        steps = list(dynamic_mutation([0]*12, [], 4))
        self.assertEqual(len(steps), 61)
        self.assertEqual(steps, list(dynamic_mutation([0]*12, [], 4)))
        self.assertTrue(set(steps[-1]['child']) <= {0, 1})


class RealValuedTest(unittest.TestCase):
    def test_bounds_and_seed(self):
        steps = list(real_valued([0]*12, [1]*12, 4))
        self.assertTrue(all(0 <= value <= 1 for value in steps[-1]['child']))
        self.assertEqual(steps, list(real_valued([0]*12, [1]*12, 4)))
        with self.assertRaises(ValueError):
            list(real_valued([0], [1, 0]))
