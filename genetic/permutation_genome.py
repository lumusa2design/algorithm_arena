import random


def permutation_genome(parent_a, parent_b, seed=7):
    values = list(range(len(parent_a)))
    random.Random(seed).shuffle(values)
    child = []
    for i, value in enumerate(values):
        child.append(value)
        yield {'child': list(child), 'focus': i, 'message': f'Posicion {i}: elemento {value}'}
    yield {'child': child, 'focus': -1, 'done': True, 'message': 'Permutacion sin elementos repetidos'}
