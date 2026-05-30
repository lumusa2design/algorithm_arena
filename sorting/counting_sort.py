def counting_sort(arr):
    if not arr:
        return
    minimum, maximum = min(arr), max(arr)
    counts = [0] * (maximum - minimum + 1)
    for i, value in enumerate(arr):
        counts[value - minimum] += 1
        yield ("count", i, i)
    pos = 0
    for index, count in enumerate(counts):
        for _ in range(count):
            arr[pos] = index + minimum
            yield ("write", pos, pos)
            pos += 1
