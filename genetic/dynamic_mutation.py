import random


def dynamic_mutation(parent_a, parent_b, seed=7):
    rng, child = random.Random(seed), list(parent_a)
    for generation in range(5):
        rate = 0.30 - generation * 0.06
        for i in range(len(child)):
            if rng.random() < rate:
                child[i] = 1 - child[i]
            yield {'child': list(child), 'focus': i,
                   'message': f'Generacion {generation + 1}; tasa de mutacion {rate:.2f}'}
    yield {'child': child, 'focus': -1, 'done': True, 'message': 'Cinco generaciones completadas'}
