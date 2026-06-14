def sentinel_search(values, target):
    """Linear search with a temporary sentinel, without altering the input."""
    if not values:
        yield (-1, 0, -1, 'not_found')
        return
    items = list(values) + [target]
    index = 0
    while True:
        if index < len(values):
            yield (index, index, len(values) - 1, 'compare')
        if items[index] == target:
            break
        index += 1
    if index < len(values):
        yield (index, index, index, 'found')
    else:
        yield (-1, 0, len(values) - 1, 'not_found')
