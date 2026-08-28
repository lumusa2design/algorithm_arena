import unittest
from search.n_queens import n_queens


class NQueensTest(unittest.TestCase):
    def test_solutions_and_constraints(self):
        states = list(n_queens(4))
        self.assertEqual(states[-1]['count'], 2)
        for state in states:
            if state['action'] == 'solution':
                cols = state['columns']
                self.assertEqual(len(set(cols)), 4)
                self.assertTrue(all(abs(cols[i] - cols[j]) != j - i for i in range(4) for j in range(i + 1, 4)))
        self.assertEqual(list(n_queens(1))[-1]['count'], 1)
