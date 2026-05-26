def odd_even_sort(arr):
    changed = True
    while changed:
        changed = False
        for start in (1, 0):
            for i in range(start, len(arr) - 1, 2):
                yield ("compare", i, i + 1)
                if arr[i] > arr[i + 1]:
                    arr[i], arr[i + 1] = arr[i + 1], arr[i]
                    yield ("swap", i, i + 1)
                    changed = True
