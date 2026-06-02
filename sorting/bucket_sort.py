def bucket_sort(arr):
    if not arr:
        return
    low, high = min(arr), max(arr)
    buckets = [[] for _ in arr]
    for i, value in enumerate(arr):
        index = (value - low) * (len(arr) - 1) // (high - low) if high != low else 0
        buckets[index].append(value)
        yield ("bucket", i, i)
    pos = 0
    for bucket in buckets:
        for i in range(1, len(bucket)):
            value, j = bucket[i], i
            while j and bucket[j - 1] > value:
                bucket[j] = bucket[j - 1]
                j -= 1
            bucket[j] = value
        for value in bucket:
            arr[pos] = value
            yield ("write", pos, pos)
            pos += 1
