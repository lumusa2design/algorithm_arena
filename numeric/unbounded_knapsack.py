import random


def unbounded_knapsack(capacity, seed=0):
    rng = random.Random(seed)
    items = [(rng.randint(1, 10), rng.randint(2, 20)) for _ in range(5)]
    labels = [f'{weight}/{value}' for weight, value in items]
    best = [0] * (capacity + 1)
    for remaining in range(1, capacity + 1):
        for i, (weight, value) in enumerate(items):
            if weight <= remaining:
                best[remaining] = max(best[remaining], best[remaining - weight] + value)
                yield {'values': labels, 'focus': i,
                       'message': f'Capacidad {remaining}, objeto {i}, mejor valor {best[remaining]}'}
    yield {'values': labels, 'result': best[capacity], 'items': items, 'done': True,
           'message': f'Mochila con repeticion: valor {best[capacity]}'}
