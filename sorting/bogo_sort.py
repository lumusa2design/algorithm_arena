import random


def bogo_sort(arr, max_attempts=10000):
    for _ in range(max_attempts):
        ordered = True
        for i in range(len(arr) - 1):
            yield ('compare', i, i + 1)
            if arr[i] > arr[i + 1]:
                ordered = False
                break
        if ordered:
            return
        for i in range(len(arr) - 1, 0, -1):
            j = random.randrange(i + 1)
            if i != j:
                arr[i], arr[j] = arr[j], arr[i]
                yield ('swap', i, j)
    yield ('limit', 0, 0)
