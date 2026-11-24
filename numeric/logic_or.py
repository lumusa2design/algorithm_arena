def logic_or(n, other=0):
    a, b = bool(n), bool(other)
    yield {'values': [int(a), int(b)], 'focus': 0, 'message': f'Entrada A = {int(a)}'}
    yield {'values': [int(a), int(b)], 'focus': 1, 'message': f'Entrada B = {int(b)}'}
    result = a or b
    yield {'values': [int(a), int(b), int(result)], 'result': result, 'done': True,
           'message': f'{int(a)} OR {int(b)} = {int(result)}'}
