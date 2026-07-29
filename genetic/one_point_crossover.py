import random


def one_point_crossover(parent_a, parent_b, seed=7):
    if len(parent_a) != len(parent_b):
        raise ValueError('Los progenitores deben tener la misma longitud')
    if len(parent_a) < 2:
        yield {'child': list(parent_a), 'focus': -1, 'done': True, 'message': 'Se necesitan al menos dos genes'}
        return
    cut = random.Random(seed).randrange(1, len(parent_a))
    child = []
    for i in range(len(parent_a)):
        child.append(parent_a[i] if i < cut else parent_b[i])
        yield {'child': list(child), 'focus': i, 'message': f'Corte en {cut}; gen {i} de ' + ('A' if i < cut else 'B')}
    yield {'child': child, 'focus': -1, 'done': True, 'message': f'Cruce completado; corte en {cut}'}
