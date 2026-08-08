def stalin_sort(arr):
    """Keep a non-decreasing subsequence by discarding out-of-order values."""
    if not arr:
        return
    index = 1
    while index < len(arr):
        yield ('compare', index - 1, index)
        if arr[index] < arr[index - 1]:
            arr.pop(index)
            yield ('remove', min(index, len(arr) - 1), min(index, len(arr) - 1))
        else:
            index += 1
