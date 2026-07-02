def fibonacci(n, other=0):
    values = []
    a, b = 0, 1
    for i in range(n):
        values.append(a)
        yield {'values': list(values), 'message': f'Termino {i}: {a}'}
        a, b = b, a + b
    yield {'values': values, 'message': f'Secuencia de {n} terminos completada', 'done': True}
