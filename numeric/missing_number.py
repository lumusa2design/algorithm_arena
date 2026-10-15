import random


def missing_number(n, missing=0):
    missing = min(missing, n)
    values = [value for value in range(n + 1) if value != missing]
    random.Random(7).shuffle(values)
    result = n
    for i, value in enumerate(values):
        result ^= i ^ value
        yield {'values': list(values), 'focus': i, 'message': f'XOR acumulado: {result}'}
    yield {'values': values, 'result': result, 'done': True, 'message': f'Numero ausente: {result}'}
