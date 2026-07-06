def euclid(n, other=0):
    a, b = n, other
    while b:
        remainder = a % b
        yield {'values': [a, b, remainder], 'message': f'{a} mod {b} = {remainder}'}
        a, b = b, remainder
    yield {'values': [a], 'result': a, 'message': f'MCD = {a}', 'done': True}
