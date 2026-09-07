def greedy_change(cents, other=0):
    remaining = cents
    chosen = []
    for coin in (200, 100, 50, 20, 10, 5, 2, 1):
        while remaining >= coin:
            remaining -= coin
            chosen.append(coin)
            yield {'values': list(chosen), 'message': f'Toma moneda {coin} centimos; quedan {remaining}'}
    yield {'values': chosen, 'result': chosen, 'done': True,
           'message': f'Cambio completado: {len(chosen)} monedas'}
