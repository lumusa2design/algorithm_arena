def cocktail_sort(arr):
    start, end = 0, len(arr) - 1
    while start < end:
        changed = False
        for i in range(start, end):
            yield ("compare", i, i + 1)
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                yield ("swap", i, i + 1)
                changed = True
        if not changed:
            break
        end -= 1
        changed = False
        for i in range(end, start, -1):
            yield ("compare", i - 1, i)
            if arr[i - 1] > arr[i]:
                arr[i - 1], arr[i] = arr[i], arr[i - 1]
                yield ("swap", i - 1, i)
                changed = True
        start += 1
        if not changed:
            break
