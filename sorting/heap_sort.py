def heap_sort(arr):
    n = len(arr)
    for root in range(n // 2 - 1, -1, -1):
        yield from _sift_down(arr, root, n)
    for end in range(n - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        yield ("swap", 0, end)
        yield from _sift_down(arr, 0, end)


def _sift_down(arr, root, end):
    while 2 * root + 1 < end:
        child = 2 * root + 1
        if child + 1 < end:
            yield ("compare", child, child + 1)
            if arr[child] < arr[child + 1]:
                child += 1
        yield ("compare", root, child)
        if arr[root] >= arr[child]:
            break
        arr[root], arr[child] = arr[child], arr[root]
        yield ("swap", root, child)
        root = child
