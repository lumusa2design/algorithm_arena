import random


def nondominated_fronts(points):
    remaining = set(range(len(points)))
    fronts = []
    while remaining:
        front = [i for i in sorted(remaining) if not any(
            all(a <= b for a, b in zip(points[j], points[i])) and
            any(a < b for a, b in zip(points[j], points[i]))
            for j in remaining if j != i)]
        fronts.append(front)
        remaining.difference_update(front)
    return fronts


def crowding(front, points):
    distance = {i: 0.0 for i in front}
    for axis in (0, 1):
        ordered = sorted(front, key=lambda i: points[i][axis])
        if not ordered:
            continue
        distance[ordered[0]] = distance[ordered[-1]] = float('inf')
        span = points[ordered[-1]][axis] - points[ordered[0]][axis]
        if span:
            for k in range(1, len(ordered) - 1):
                distance[ordered[k]] += (points[ordered[k + 1]][axis] - points[ordered[k - 1]][axis]) / span
    return distance


def nsga2_selection(n, seed=0, survivors=3):
    if not 1 <= survivors <= n:
        yield {'scatter': [], 'centers': [], 'result': None, 'done': True, 'message': 'Se necesita 1 <= p <= n'}
        return
    rng = random.Random(seed)
    points = [(rng.random(), rng.random()) for _ in range(n)]
    fronts = nondominated_fronts(points)
    ranks = {node: rank for rank, front in enumerate(fronts) for node in front}
    selected = []
    scatter = [(x, y, ranks[i]) for i, (x, y) in enumerate(points)]
    for rank, front in enumerate(fronts):
        distances = crowding(front, points)
        ordered = sorted(front, key=lambda i: (-distances[i], i))
        selected.extend(ordered[:survivors - len(selected)])
        yield {'scatter': scatter, 'centers': [points[i] for i in selected],
               'message': f'Frente {rank}: {len(front)} candidatos; elegidos {len(selected)}'}
        if len(selected) == survivors:
            break
    yield {'scatter': scatter, 'centers': [points[i] for i in selected], 'result': selected,
           'objective_points': points, 'fronts': fronts, 'done': True, 'message': 'Seleccion NSGA-II terminada'}
