def ternary_search(values, target):
    low, high = 0, len(values) - 1
    while low <= high:
        third = (high - low) // 3
        left, right = low + third, high - third
        yield (left, low, high, 'compare')
        if values[left] == target:
            yield (left, low, high, 'found')
            return
        if right != left:
            yield (right, low, high, 'compare')
            if values[right] == target:
                yield (right, low, high, 'found')
                return
        if target < values[left]:
            high = left - 1
        elif target > values[right]:
            low = right + 1
        else:
            low, high = left + 1, right - 1
    yield (-1, low, high, 'not_found')
