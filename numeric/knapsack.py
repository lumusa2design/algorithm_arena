import random


def knapsack(capacity, seed=0):
    rng = random.Random(seed)
    items = [(rng.randint(1, 10), rng.randint(2, 20)) for _ in range(5)]
    labels = [f'{weight}/{value}' for weight, value in items]
    best = [0] * (capacity + 1)
    for i, (weight, value) in enumerate(items):
        for remaining in range(capacity, weight - 1, -1):
            old = best[remaining]
            best[remaining] = max(old, best[remaining - weight] + value)
            yield {'values': labels, 'focus': i,
                   'message': f'Objeto {i}: capacidad {remaining}, mejor valor {best[remaining]}'}
    yield {'values': labels, 'result': best[capacity], 'items': items, 'done': True,
           'message': f'Mochila 0/1: valor maximo {best[capacity]}'}
