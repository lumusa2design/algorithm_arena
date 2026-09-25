import math


def cholesky(n=0, other=0):
    matrix = [[4, 12, -16], [12, 37, -43], [-16, -43, 98]]
    lower = [[0.0] * 3 for _ in range(3)]
    def labels():
        return [' '.join(f'{v:.2f}' for v in row) for row in lower]
    for i in range(3):
        for j in range(i + 1):
            subtotal = sum(lower[i][k] * lower[j][k] for k in range(j))
            if i == j:
                value = matrix[i][i] - subtotal
                if value <= 0:
                    yield {'values': labels(), 'result': None, 'done': True, 'message': 'La matriz no es definida positiva'}
                    return
                lower[i][j] = math.sqrt(value)
            else:
                lower[i][j] = (matrix[i][j] - subtotal) / lower[j][j]
            yield {'values': labels(), 'focus': i, 'message': f'Calcula L[{i},{j}] = {lower[i][j]:.2f}'}
    yield {'values': labels(), 'result': lower, 'done': True, 'message': 'Descomposicion A = L L^T completada'}
