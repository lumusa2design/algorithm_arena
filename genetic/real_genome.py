import random


def real_genome(parent_a, parent_b, seed=7):
    rng, child = random.Random(seed), []
    for i in range(len(parent_a)):
        child.append(round(rng.random(), 2))
        yield {'child': list(child), 'focus': i, 'message': f'Gen real {i}: {child[-1]:.2f}'}
    yield {'child': child, 'focus': -1, 'done': True, 'message': 'Genoma real generado entre 0 y 1'}
