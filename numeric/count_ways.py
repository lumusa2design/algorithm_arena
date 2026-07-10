def count_ways(n, other=0):
    values = [1]
    if n:
        values.append(1)
    yield {'values': list(values), 'message': 'Base: 1 forma para 0 o 1 escalon'}
    for i in range(2, n + 1):
        values.append(values[-1] + values[-2])
        yield {'values': list(values), 'message': f'Escalon {i}: {values[-1]} formas'}
    yield {'values': values, 'result': values[-1], 'message': f'Formas para {n}: {values[-1]}', 'done': True}
