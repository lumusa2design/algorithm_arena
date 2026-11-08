import random


def real_valued(parent_a, parent_b, seed=7):
    if len(parent_a) != len(parent_b):
        raise ValueError('Los progenitores deben tener la misma longitud')
    rng, child = random.Random(seed), []
    for i, (a, b) in enumerate(zip(parent_a, parent_b)):
        value = (a + b) / 2
        changed = rng.random() < 0.1
        if changed:
            value = max(0.0, min(1.0, value + rng.gauss(0, 0.1)))
        child.append(round(value, 2))
        yield {'child': list(child), 'focus': i,
               'message': f'Gen {i}: media de A y B' + (' y mutacion' if changed else '')}
    yield {'child': child, 'focus': -1, 'done': True, 'message': 'Cruce aritmetico y mutacion real terminados'}
