import random


def linear_svm(n, seed=0, epochs=3):
    if n < 2 or epochs < 1:
        yield {'scatter': [], 'centers': [], 'result': None, 'done': True, 'message': 'Se necesita n >= 2 y p >= 1'}
        return
    rng = random.Random(seed)
    points = []
    for i in range(n):
        label = -1 if i % 2 == 0 else 1
        points.append((rng.uniform(0.05, 0.4) if label == -1 else rng.uniform(0.6, 0.95), rng.random(), label))
    weight = [0.0, 0.0, 0.0]
    rate, penalty = 0.1, 1.0
    scatter = [(x, y, 0 if label == -1 else 1) for x, y, label in points]
    for epoch in range(epochs):
        order = list(range(n))
        rng.shuffle(order)
        for i in order:
            x, y, label = points[i]
            features = (x, y, 1.0)
            margin = label * sum(a * b for a, b in zip(weight, features))
            weight = [w - rate * (w - penalty * label * feature if margin < 1 else w)
                      for w, feature in zip(weight, features)]
        yield {'scatter': scatter, 'centers': [], 'decision': tuple(weight),
               'message': f'Epoca {epoch + 1}; w=({weight[0]:.2f}, {weight[1]:.2f}), b={weight[2]:.2f}'}
    yield {'scatter': scatter, 'centers': [], 'decision': tuple(weight), 'result': tuple(weight),
           'samples': points, 'done': True, 'message': 'Entrenamiento SVM lineal terminado'}
