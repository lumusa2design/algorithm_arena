import random


def binary_genome(parent_a, parent_b, seed=7):
    rng, child = random.Random(seed), []
    for i in range(len(parent_a)):
        child.append(rng.randrange(2))
        yield {'child': list(child), 'focus': i, 'message': f'Gen binario {i}: {child[-1]}'}
    yield {'child': child, 'focus': -1, 'done': True, 'message': 'Genoma binario generado'}
