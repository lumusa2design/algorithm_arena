def insertion_sort(arr):
    """Sort in place while emitting comparisons and adjacent swaps."""
    for i in range(1, len(arr)):
        j = i
        while j > 0:
            yield ("compare", j - 1, j)
            if arr[j - 1] <= arr[j]:
                break
            arr[j - 1], arr[j] = arr[j], arr[j - 1]
            yield ("swap", j - 1, j)
            j -= 1
