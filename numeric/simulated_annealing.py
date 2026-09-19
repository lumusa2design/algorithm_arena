import math
import random


def simulated_annealing(iterations, seed=0):
    rng = random.Random(seed)
    current = rng.randrange(21)
    best = current
    score = lambda value: (value - 7) ** 2
    history = [current]
    for i in range(iterations):
        temperature = max(0.01, 10 * (0.9 ** i))
        candidate = max(0, min(20, current + rng.choice((-2, -1, 1, 2))))
        delta = score(candidate) - score(current)
        accepted = delta <= 0 or rng.random() < math.exp(-delta / temperature)
        if accepted:
            current = candidate
            if score(current) < score(best):
                best = current
        history.append(current)
        yield {'values': list(history), 'message': f'T={temperature:.2f}; candidato {candidate}; ' + ('aceptado' if accepted else 'rechazado')}
    yield {'values': history, 'result': best, 'done': True,
           'message': f'Mejor x={best}; coste (x-7)^2={score(best)}'}
