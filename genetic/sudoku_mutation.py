import random
from genetic.sudoku_genetic import PUZZLE, errors


def sudoku_mutation(parent_a, parent_b, seed=7):
    rng = random.Random(seed)
    board = []
    for row in PUZZLE:
        missing = [value for value in (1, 2, 3, 4) if value not in row]
        rng.shuffle(missing)
        board.append([missing.pop() if value == 0 else value for value in row])
    yield {'board': tuple(map(tuple, board)), 'clues': PUZZLE, 'focus': -1,
           'message': f'Tablero inicial: {errors(board)} conflictos'}
    for step in range(10):
        row = rng.randrange(4)
        mutable = [col for col in range(4) if PUZZLE[row][col] == 0]
        if len(mutable) >= 2:
            i, j = rng.sample(mutable, 2)
            board[row][i], board[row][j] = board[row][j], board[row][i]
        yield {'board': tuple(map(tuple, board)), 'clues': PUZZLE, 'focus': -1,
               'message': f'Mutacion {step + 1}: permuta celdas libres de fila {row}'}
    yield {'board': tuple(map(tuple, board)), 'clues': PUZZLE, 'result': tuple(map(tuple, board)),
           'focus': -1, 'done': True, 'message': f'Mutacion terminada: {errors(board)} conflictos'}
