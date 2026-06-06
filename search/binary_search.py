def binary_search(values, target):
    low, high = 0, len(values) - 1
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
