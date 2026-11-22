def logic_and(n, other=0):
    a, b = bool(n), bool(other)
    yield {'values': [int(a), int(b)], 'focus': 0, 'message': f'Entrada A = {int(a)}'}
    yield {'values': [int(a), int(b)], 'focus': 1, 'message': f'Entrada B = {int(b)}'}
    result = a and b
    yield {'values': [int(a), int(b), int(result)], 'result': result, 'done': True,
           'message': f'{int(a)} AND {int(b)} = {int(result)}'}
