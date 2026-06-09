def interpolation_search(values, target):
    low, high = 0, len(values) - 1
    while low <= high and values[low] <= target <= values[high]:
        if values[low] == values[high]:
            pos = low
        else:
            pos = low + (target - values[low]) * (high - low) // (values[high] - values[low])
        yield (pos, low, high, 'compare')
        if values[pos] == target:
            yield (pos, low, high, 'found')
            return
        if values[pos] < target:
            low = pos + 1
        else:
            high = pos - 1
    yield (-1, low, high, 'not_found')
