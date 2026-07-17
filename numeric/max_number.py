import random


def max_number(n, other=0):
    rng = random.Random(other)
    values = [rng.randrange(100) for _ in range(n)]
    if not values:
        yield {'values': [], 'result': None, 'message': 'No existe maximo de una lista vacia', 'done': True}
        return
    maximum = values[0]
    for i, value in enumerate(values):
        maximum = max(maximum, value)
        yield {'values': list(values), 'focus': i, 'message': f'Posicion {i}; maximo actual: {maximum}'}
    yield {'values': values, 'result': maximum, 'message': f'Maximo: {maximum}', 'done': True}
