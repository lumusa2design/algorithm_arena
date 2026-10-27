def run_aware_sort(arr):
    n = len(arr)
    if n < 2:
        return
    runs, start = [], 0
    for i in range(1, n):
        yield ('compare', i - 1, i)
        if arr[i] < arr[i - 1]:
            runs.append((start, i))
            start = i
    runs.append((start, n))
    while len(runs) > 1:
        next_runs = []
        for index in range(0, len(runs), 2):
            left_start, left_end = runs[index]
            if index + 1 == len(runs):
                next_runs.append((left_start, left_end))
                continue
            _, right_end = runs[index + 1]
            left, right = arr[left_start:left_end], arr[left_end:right_end]
            i = j = 0
            for position in range(left_start, right_end):
                if j == len(right) or (i < len(left) and left[i] <= right[j]):
                    arr[position] = left[i]
                    i += 1
                else:
                    arr[position] = right[j]
                    j += 1
                yield ('write', position, position)
            next_runs.append((left_start, right_end))
        runs = next_runs
