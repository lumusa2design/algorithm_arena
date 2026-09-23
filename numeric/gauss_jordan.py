def gauss_jordan(n=0, other=0):
    matrix = [[2.0, 1.0, -1.0, 8.0], [-3.0, -1.0, 2.0, -11.0], [-2.0, 1.0, 2.0, -3.0]]
    def labels():
        return [' '.join(f'{v:.2f}' for v in row) for row in matrix]
    for column in range(3):
        pivot = max(range(column, 3), key=lambda row: abs(matrix[row][column]))
        if abs(matrix[pivot][column]) < 1e-12:
            yield {'values': labels(), 'result': None, 'done': True, 'message': 'Sistema singular'}
            return
        matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
        divisor = matrix[column][column]
        matrix[column] = [value / divisor for value in matrix[column]]
        yield {'values': labels(), 'focus': column, 'message': f'Normaliza pivote en fila {column}'}
        for row in range(3):
            if row == column:
                continue
            factor = matrix[row][column]
            matrix[row] = [a - factor * b for a, b in zip(matrix[row], matrix[column])]
            yield {'values': labels(), 'focus': row, 'message': f'Elimina columna {column} en fila {row}'}
    result = [row[-1] for row in matrix]
    yield {'values': labels(), 'result': result, 'done': True, 'message': f'Solucion: {result}'}
