import random


def min_number(n, other=0):
    rng = random.Random(other)
    values = [rng.randrange(100) for _ in range(n)]
    if not values:
        yield {'values': [], 'result': None, 'message': 'No existe minimo de una lista vacia', 'done': True}
        return
    minimum = values[0]
    for i, value in enumerate(values):
        minimum = min(minimum, value)
        yield {'values': list(values), 'focus': i, 'message': f'Posicion {i}; minimo actual: {minimum}'}
    yield {'values': values, 'result': minimum, 'message': f'Minimo: {minimum}', 'done': True}
