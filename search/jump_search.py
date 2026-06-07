import math

def jump_search(values, target):
    n = len(values)
    step = max(1, math.isqrt(n))
    start = 0
    while start < n:
        end = min(start + step, n)
        yield (end - 1, start, end - 1, 'compare')
        if values[end - 1] >= target:
            for index in range(start, end):
                yield (index, start, end - 1, 'compare')
                if values[index] == target:
                    yield (index, start, end - 1, 'found')
                    return
                if values[index] > target:
                    break
            break
        start = end
    yield (-1, 0, n - 1, 'not_found')
