import random


def evaluate(tree, x):
    if not isinstance(tree, tuple):
        return x if tree == 'x' else tree
    op, left, right = tree
    a, b = evaluate(left, x), evaluate(right, x)
    return {'+': lambda: a + b, '-': lambda: a - b, '*': lambda: a * b}[op]()


def expression_tree(parent_a, parent_b, seed=7):
    rng = random.Random(seed)
    def generate(depth):
        if depth == 0:
            return rng.choice(('x', 1, 2, 3))
        return (rng.choice(('+', '-', '*')), generate(depth - 1), generate(depth - 1))
    first, second = generate(2), generate(2)
    yield {'tree': first, 'focus': -1, 'message': f'Arbol A; para x=2 vale {evaluate(first, 2)}'}
    yield {'tree': second, 'focus': -1, 'message': f'Arbol B; para x=2 vale {evaluate(second, 2)}'}
    child = (first[0], second[1], first[2])
    yield {'tree': child, 'focus': -1, 'message': 'Cruce: subarbol izquierdo de B'}
    child = (child[0], child[1], generate(1))
    yield {'tree': child, 'focus': -1, 'done': True, 'result': child,
           'message': f'Mutacion del subarbol derecho; x=2 da {evaluate(child, 2)}'}
