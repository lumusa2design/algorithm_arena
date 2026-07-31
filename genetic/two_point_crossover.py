import random


def two_point_crossover(parent_a, parent_b, seed=7):
    if len(parent_a) != len(parent_b):
        raise ValueError('Los progenitores deben tener la misma longitud')
    if len(parent_a) < 3:
        yield {'child': list(parent_a), 'focus': -1, 'done': True, 'message': 'Se necesitan al menos tres genes'}
        return
    left, right = sorted(random.Random(seed).sample(range(1, len(parent_a)), 2))
    child = []
    for i in range(len(parent_a)):
        from_b = left <= i < right
        child.append(parent_b[i] if from_b else parent_a[i])
        yield {'child': list(child), 'focus': i, 'message': f'Cortes {left} y {right}; gen {i} de ' + ('B' if from_b else 'A')}
    yield {'child': child, 'focus': -1, 'done': True, 'message': f'Cruce completado; cortes {left} y {right}'}
