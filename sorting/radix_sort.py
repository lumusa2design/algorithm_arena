def radix_sort(arr):
    if not arr:
        return
    # Offset keeps every key non-negative while preserving numeric order.
    offset = min(0, min(arr))
    maximum = max(arr) - offset
    exp = 1
    while maximum // exp:
        buckets = [[] for _ in range(10)]
        for i, value in enumerate(arr):
            buckets[((value - offset) // exp) % 10].append(value)
            yield ("count", i, i)
        pos = 0
        for bucket in buckets:
            for value in bucket:
                arr[pos] = value
                yield ("write", pos, pos)
                pos += 1
        exp *= 10
