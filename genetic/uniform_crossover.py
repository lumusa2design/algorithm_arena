import random


def uniform_crossover(parent_a, parent_b, seed=7):
    if len(parent_a) != len(parent_b):
        raise ValueError('Los progenitores deben tener la misma longitud')
    rng, child = random.Random(seed), []
    for i in range(len(parent_a)):
        choose_a = rng.randrange(2) == 0
        child.append(parent_a[i] if choose_a else parent_b[i])
        yield {'child': list(child), 'focus': i, 'message': f'Gen {i} elegido de ' + ('A' if choose_a else 'B')}
    yield {'child': child, 'focus': -1, 'done': True, 'message': 'Cruce uniforme terminado'}
