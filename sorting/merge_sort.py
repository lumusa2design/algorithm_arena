def merge_sort(arr):
    yield from _merge_sort(arr, 0, len(arr))


def _merge_sort(arr, start, end):
    if end - start < 2:
        return
    middle = (start + end) // 2
    yield from _merge_sort(arr, start, middle)
    yield from _merge_sort(arr, middle, end)
    left, right = arr[start:middle], arr[middle:end]
    i = j = 0
    for pos in range(start, end):
        if j == len(right) or (i < len(left) and left[i] <= right[j]):
            arr[pos] = left[i]
            i += 1
        else:
            arr[pos] = right[j]
            j += 1
        yield ("write", pos, pos)
