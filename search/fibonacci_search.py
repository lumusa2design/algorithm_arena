def fibonacci_search(values, target):
    n = len(values)
    a, b = 0, 1
    total = a + b
    while total < n:
        a, b = b, total
        total = a + b
    offset = -1
    while total > 1:
        index = min(offset + a, n - 1)
        yield (index, offset + 1, min(n - 1, offset + total), 'compare')
        if values[index] < target:
            total, b, a = b, a, b - a
            offset = index
        elif values[index] > target:
            total, b, a = a, b - a, 2 * a - b
        else:
            yield (index, offset + 1, min(n - 1, offset + total), 'found')
            return
    if b and offset + 1 < n:
        index = offset + 1
        yield (index, index, index, 'compare')
        if values[index] == target:
            yield (index, index, index, 'found')
            return
    yield (-1, 0, n - 1, 'not_found')
