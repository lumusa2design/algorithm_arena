import random
from sorting.bogo_sort import bogo_sort


def bogobogo_sort(arr, max_attempts=1000):
    if len(arr) < 2:
        return
    for attempt in range(max_attempts):
        ordered = True
        for i in range(len(arr) - 1):
            yield ('compare', i, i + 1)
            if arr[i] > arr[i + 1]:
                ordered = False
                break
        if ordered:
            return
        if attempt:
            for i in range(len(arr) - 1, 0, -1):
                j = random.randrange(i + 1)
                if i != j:
                    arr[i], arr[j] = arr[j], arr[i]
                    yield ('swap', i, j)
        prefix = arr[:-1]
        for event in bogo_sort(prefix, max_attempts=max_attempts):
            if event[0] == 'swap':
                arr[:len(prefix)] = prefix
            yield event
            if event[0] == 'limit':
                return
    yield ('limit', 0, 0)
