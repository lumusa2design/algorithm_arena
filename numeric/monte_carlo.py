import random


def monte_carlo(n, other=0):
    rng = random.Random(other)
    points = []
    inside = 0
    for i in range(n):
        x, y = rng.random(), rng.random()
        hit = x*x + y*y <= 1
        points.append((x, y, hit))
        inside += hit
        yield {'points': list(points), 'message': f'Dentro: {inside}/{i + 1}; pi aprox. {4 * inside / (i + 1):.5f}'}
    result = 4 * inside / n if n else None
    yield {'points': points, 'result': result, 'done': True,
           'message': f'Pi aprox. {result:.5f}' if n else 'Se necesita al menos una muestra'}
