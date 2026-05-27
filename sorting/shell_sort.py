def shell_sort(arr):
    """Shell sort with gapped adjacent swaps exposed for animation."""
    gap = len(arr) // 2
    while gap:
        for i in range(gap, len(arr)):
            j = i
            while j >= gap:
                yield ("compare", j - gap, j)
                if arr[j - gap] <= arr[j]:
                    break
                arr[j - gap], arr[j] = arr[j], arr[j - gap]
                yield ("swap", j - gap, j)
                j -= gap
        gap //= 2
