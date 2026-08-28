def n_queens(n):
    if n < 1:
        raise ValueError('El tablero debe tener al menos una casilla por lado')
    columns = [-1] * n
    count = 0
    def solve(row):
        nonlocal count
        if row == n:
            count += 1
            yield {'columns': tuple(columns), 'action': 'solution', 'count': count, 'row': -1, 'col': -1}
            return
        for col in range(n):
            if any(previous == col or abs(previous - col) == row - previous_row
                   for previous_row, previous in enumerate(columns[:row])):
                continue
            columns[row] = col
            yield {'columns': tuple(columns), 'action': 'place', 'count': count, 'row': row, 'col': col}
            yield from solve(row + 1)
            columns[row] = -1
            yield {'columns': tuple(columns), 'action': 'remove', 'count': count, 'row': row, 'col': col}
    yield from solve(0)
    yield {'columns': tuple(columns), 'action': 'done', 'count': count, 'row': -1, 'col': -1}
