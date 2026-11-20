def limited_change(cents, stock=0):
    remaining = cents
    chosen = []
    for coin in (200, 100, 50, 20, 10, 5, 2, 1):
        used = 0
        while remaining >= coin and used < stock:
            remaining -= coin
            chosen.append(coin)
            used += 1
            yield {'values': list(chosen), 'message': f'Toma {coin} centimos; quedan {remaining}; usados {used}/{stock}'}
    yield {'values': chosen, 'result': chosen, 'remaining': remaining, 'done': True,
           'message': 'Cambio exacto obtenido' if not remaining else f'El metodo voraz deja {remaining} centimos sin cubrir'}
