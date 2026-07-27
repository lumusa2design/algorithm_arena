import random


def mutation(parent_a, parent_b, seed=7):
    rng = random.Random(seed)
    child = list(parent_a)
    for i in range(len(child)):
        changed = rng.random() < 0.2
        if changed:
            child[i] = 1 - child[i]
        yield {'child': list(child), 'focus': i, 'message': f'Gen {i}: ' + ('mutado' if changed else 'sin cambio')}
    yield {'child': child, 'focus': -1, 'done': True, 'message': 'Mutacion terminada'}
