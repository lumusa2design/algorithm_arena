def tim_sort(arr, min_run=32):
    """Fixed-run insertion and merge variant, matching the source project."""
    if min_run <= 0:
        raise ValueError("min_run must be positive")
    n = len(arr)
    for start in range(0, n, min_run):
        end = min(start + min_run, n)
        for i in range(start + 1, end):
            j = i
            while j > start:
                yield ("compare", j - 1, j)
                if arr[j - 1] <= arr[j]:
                    break
                arr[j - 1], arr[j] = arr[j], arr[j - 1]
                yield ("swap", j - 1, j)
                j -= 1
    width = min_run
    while width < n:
        for start in range(0, n, 2 * width):
            middle, end = min(start + width, n), min(start + 2 * width, n)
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
        width *= 2
