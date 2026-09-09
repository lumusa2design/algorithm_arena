def bead_sort(arr):
    if any(not isinstance(value, int) or value < 0 for value in arr):
        raise ValueError('Bead Sort necesita enteros no negativos')
    if not arr:
        return
    columns = [0] * max(arr)
    for i, value in enumerate(arr):
        for column in range(value):
            columns[column] += 1
        yield ('bead', i, i)
    size = len(arr)
    result = [sum(count >= size - row for count in columns) for row in range(size)]
    for i, value in enumerate(result):
        arr[i] = value
        yield ('write', i, i)
