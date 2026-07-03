def lucas(n, other=0):
    values, a, b = [], 2, 1
    for i in range(n + 1):
        values.append(a)
        yield {'values': list(values), 'message': f'L({i}) = {a}'}
        a, b = b, a + b
    yield {'values': values, 'result': values[-1], 'message': f'L({n}) = {values[-1]}', 'done': True}
