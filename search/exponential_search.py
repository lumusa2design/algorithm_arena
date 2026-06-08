def exponential_search(values, target):
    n = len(values)
    if not n:
        yield (-1, 0, -1, 'not_found')
        return
    yield (0, 0, 0, 'compare')
    if values[0] == target:
        yield (0, 0, 0, 'found')
        return
    bound = 1
    while bound < n:
        yield (bound, bound // 2, bound, 'compare')
        if values[bound] >= target:
            break
        bound *= 2
    low, high = bound // 2, min(bound, n - 1)
    while low <= high:
        mid = (low + high) // 2
        yield (mid, low, high, 'compare')
        if values[mid] == target:
            yield (mid, low, high, 'found')
            return
        if values[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    yield (-1, low, high, 'not_found')
