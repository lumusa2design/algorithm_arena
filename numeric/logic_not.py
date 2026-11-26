def logic_not(n, other=0):
    value = bool(n)
    yield {'values': [int(value)], 'focus': 0, 'message': f'Entrada = {int(value)}'}
    result = not value
    yield {'values': [int(value), int(result)], 'result': result, 'done': True,
           'message': f'NOT {int(value)} = {int(result)}'}
