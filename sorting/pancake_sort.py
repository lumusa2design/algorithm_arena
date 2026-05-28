def pancake_sort(arr):
    for end in range(len(arr) - 1, 0, -1):
        largest = 0
        for i in range(1, end + 1):
            yield ("compare", largest, i)
            if arr[i] > arr[largest]:
                largest = i
        if largest == end:
            continue
        if largest:
            yield from _flip(arr, largest)
        yield from _flip(arr, end)


def _flip(arr, end):
    start = 0
    while start < end:
        arr[start], arr[end] = arr[end], arr[start]
        yield ("swap", start, end)
        start += 1
        end -= 1
