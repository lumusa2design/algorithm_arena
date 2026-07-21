import random


def mean(n, other=0):
    rng = random.Random(other)
    values = [rng.randrange(100) for _ in range(n)]
    if not values:
        yield {'values': [], 'result': None, 'message': 'La media de una lista vacia no esta definida', 'done': True}
        return
    total = 0
    for i, value in enumerate(values):
        total += value
        yield {'values': list(values), 'focus': i, 'message': f'Suma acumulada: {total}; elementos: {i + 1}'}
    result = total / n
    yield {'values': values, 'result': result, 'message': f'Media: {total} / {n} = {result:.4f}', 'done': True}
