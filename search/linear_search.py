def linear_search(values, target):
    for index, value in enumerate(values):
        yield (index, index, len(values) - 1, 'compare')
        if value == target:
            yield (index, index, index, 'found')
            return
    yield (-1, 0, len(values) - 1, 'not_found')
