def tribonacci(n, other=0):
    values, a, b, c = [], 0, 0, 1
    for i in range(n + 1):
        values.append(a)
        yield {'values': list(values), 'message': f'T({i}) = {a}'}
        a, b, c = b, c, a + b + c
    yield {'values': values, 'result': values[-1], 'message': f'T({n}) = {values[-1]}', 'done': True}
