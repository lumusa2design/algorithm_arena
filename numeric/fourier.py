import math


def fourier(terms, degrees=0):
    x = math.radians(degrees)
    total, history = 0.0, []
    for k in range(terms):
        harmonic = 2 * k + 1
        total += 4 / math.pi * math.sin(harmonic * x) / harmonic
        history.append(round(total, 6))
        yield {'values': list(history), 'message': f'Armonico {harmonic}; suma {total:.6f}'}
    yield {'values': history, 'result': total, 'done': True,
           'message': f'Serie de onda cuadrada en {degrees} grados: {total:.6f}'}
