import random


def kmeans(n, seed=0, clusters=3):
    if n < 1 or clusters < 1 or clusters > n:
        yield {'scatter': [], 'centers': [], 'result': None, 'done': True,
               'message': 'Se necesita 1 <= p <= n'}
        return
    rng = random.Random(seed)
    points = [(rng.random(), rng.random()) for _ in range(n)]
    centers = list(points[:clusters])
    assignments = [-1] * n
    for iteration in range(20):
        new_assignments = [min(range(clusters), key=lambda k: (point[0] - centers[k][0])**2 + (point[1] - centers[k][1])**2)
                           for point in points]
        for group in range(clusters):
            members = [point for point, assignment in zip(points, new_assignments) if assignment == group]
            if members:
                centers[group] = (sum(point[0] for point in members) / len(members),
                                  sum(point[1] for point in members) / len(members))
        yield {'scatter': [(x, y, group) for (x, y), group in zip(points, new_assignments)],
               'centers': list(centers), 'message': f'Iteracion {iteration + 1}; recalcula centroides'}
        if assignments == new_assignments:
            assignments = new_assignments
            break
        assignments = new_assignments
    yield {'scatter': [(x, y, group) for (x, y), group in zip(points, assignments)], 'centers': list(centers),
           'result': list(assignments), 'done': True, 'message': 'Agrupacion terminada'}
