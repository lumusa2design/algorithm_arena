import random

PUZZLE = ((1, 0, 0, 4), (0, 4, 1, 0), (0, 1, 4, 0), (4, 0, 0, 1))


def errors(board):
    total = sum(4 - len({board[r][c] for r in range(4)}) for c in range(4))
    total += sum(4 - len({board[r + dr][c + dc] for dr in range(2) for dc in range(2)})
                 for r in (0, 2) for c in (0, 2))
    return total


def sudoku_genetic(parent_a, parent_b, seed=7):
    rng = random.Random(seed)
    def individual():
        rows = []
        for row in PUZZLE:
            missing = [value for value in (1, 2, 3, 4) if value not in row]
            rng.shuffle(missing)
            rows.append(tuple(missing.pop() if value == 0 else value for value in row))
        return tuple(rows)
    population = [individual() for _ in range(30)]
    best = None
    for generation in range(100):
        population.sort(key=errors)
        best = population[0]
        score = errors(best)
        yield {'board': best, 'clues': PUZZLE, 'focus': -1, 'message': f'Generacion {generation}: {score} conflictos'}
        if score == 0:
            break
        new_population = [best]
        while len(new_population) < len(population):
            a = min(rng.sample(population, 3), key=errors)
            b = min(rng.sample(population, 3), key=errors)
            child = [list(a[row] if rng.randrange(2) == 0 else b[row]) for row in range(4)]
            row = rng.randrange(4)
            mutable = [col for col in range(4) if PUZZLE[row][col] == 0]
            if len(mutable) >= 2 and rng.random() < 0.7:
                i, j = rng.sample(mutable, 2)
                child[row][i], child[row][j] = child[row][j], child[row][i]
            new_population.append(tuple(tuple(row) for row in child))
        population = new_population
    yield {'board': best, 'clues': PUZZLE, 'result': best, 'done': True, 'focus': -1,
           'message': 'Solucion encontrada' if errors(best) == 0 else f'Finalizado con {errors(best)} conflictos'}
