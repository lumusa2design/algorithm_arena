import unittest
from genetic.sudoku_genetic import sudoku_genetic, PUZZLE, errors


class GeneticSudokuTest(unittest.TestCase):
    def test_clues_rows_and_elitism(self):
        states = list(sudoku_genetic([], [], 7))
        scores = [errors(state['board']) for state in states]
        self.assertEqual(scores, sorted(scores, reverse=True))
        for state in states:
            for r in range(4):
                self.assertEqual(sorted(state['board'][r]), [1, 2, 3, 4])
                for c in range(4):
                    if PUZZLE[r][c]:
                        self.assertEqual(state['board'][r][c], PUZZLE[r][c])
