import unittest
from genetic.sudoku_mutation import sudoku_mutation
from genetic.sudoku_genetic import PUZZLE


class SudokuMutationTest(unittest.TestCase):
    def test_preserves_clues_and_rows(self):
        states = list(sudoku_mutation([], [], 7))
        for state in states:
            for r in range(4):
                self.assertEqual(sorted(state['board'][r]), [1, 2, 3, 4])
                for c in range(4):
                    if PUZZLE[r][c]:
                        self.assertEqual(state['board'][r][c], PUZZLE[r][c])
