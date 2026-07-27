import unittest
from genetic.mutation import mutation


class MutationTest(unittest.TestCase):
    def test_seed_and_non_mutation_of_input(self):
        parent = [0, 1, 1, 0]
        result = list(mutation(parent, [], seed=7))[-1]['child']
        self.assertEqual(len(result), 4)
        self.assertEqual(parent, [0, 1, 1, 0])
        self.assertEqual(result, list(mutation(parent, [], seed=7))[-1]['child'])
