import random


def roulette_selection(parent_a, parent_b, seed=7):
    a, b = sum(parent_a), sum(parent_b)
    probability_a = a / (a + b) if a + b else 0.5
    yield {'child': [], 'focus': -1, 'message': f'Aptitud A={a}, B={b}; probabilidad A={probability_a:.2f}'}
    draw = random.Random(seed).random()
    selected = parent_a if draw < probability_a else parent_b
    yield {'child': list(selected), 'focus': -1, 'done': True,
           'message': f'Sorteo {draw:.2f}: seleccionado ' + ('A' if draw < probability_a else 'B')}
