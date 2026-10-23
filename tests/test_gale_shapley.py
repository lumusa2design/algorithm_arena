import unittest
from numeric.gale_shapley import gale_shapley


class GaleShapleyTest(unittest.TestCase):
    def test_matching_is_stable(self):
        result = list(gale_shapley())[-1]
        partners, proposers, receivers = result['result'], result['proposers'], result['receivers']
        self.assertEqual(sorted(partners), [0, 1, 2])
        for proposer in range(3):
            current = partners.index(proposer)
            for receiver in proposers[proposer][:proposers[proposer].index(current)]:
                self.assertLess(receivers[receiver].index(partners[receiver]), receivers[receiver].index(proposer))
