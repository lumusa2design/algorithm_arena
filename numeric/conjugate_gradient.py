def conjugate_gradient(n=0, other=0):
    # Fixed positive-definite system: [[4,1],[1,3]] x = [1,2].
    x = [0.0, 0.0]
    residual = [1.0, 2.0]
    direction = list(residual)
    square = sum(value * value for value in residual)
    for iteration in range(10):
        if square < 1e-20:
            break
        product = [4 * direction[0] + direction[1], direction[0] + 3 * direction[1]]
        step = square / sum(a * b for a, b in zip(direction, product))
        x = [a + step * b for a, b in zip(x, direction)]
        residual = [a - step * b for a, b in zip(residual, product)]
        next_square = sum(value * value for value in residual)
        yield {'values': [round(v, 6) for v in x], 'message': f'Iteracion {iteration + 1}; residuo^2 = {next_square:.6g}'}
        if next_square < 1e-20:
            square = next_square
            break
        beta = next_square / square
        direction = [r + beta * p for r, p in zip(residual, direction)]
        square = next_square
    yield {'values': [round(v, 6) for v in x], 'result': x, 'done': True,
           'message': f'Solucion aproximada: ({x[0]:.6f}, {x[1]:.6f})'}
