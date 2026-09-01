import random


def fractional_knapsack(capacity, seed=0):
    rng = random.Random(seed)
    items = [(rng.randint(1, 10), rng.randint(2, 20)) for _ in range(5)]
    items.sort(key=lambda item: item[1] / item[0], reverse=True)
    labels = [f'{weight}/{value}' for weight, value in items]
    total, remaining = 0.0, capacity
    for i, (weight, value) in enumerate(items):
        used = min(remaining, weight)
        total += value * used / weight
        remaining -= used
        yield {'values': labels, 'focus': i,
               'message': f'Objeto {i}: usa {used}/{weight}, valor acumulado {total:.2f}'}
        if not remaining:
            break
    yield {'values': labels, 'result': total, 'items': items, 'done': True,
           'message': f'Mochila fraccionaria: valor {total:.2f}'}
