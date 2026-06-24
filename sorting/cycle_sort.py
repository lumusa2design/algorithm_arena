def cycle_sort(arr):
    for start in range(len(arr) - 1):
        value = arr[start]
        position = start
        for i in range(start + 1, len(arr)):
            yield ('held_compare', i, i)
            if arr[i] < value:
                position += 1
        if position == start:
            continue
        while value == arr[position]:
            position += 1
        arr[position], value = value, arr[position]
        yield ('write', position, position)
        while position != start:
            position = start
            for i in range(start + 1, len(arr)):
                yield ('held_compare', i, i)
                if arr[i] < value:
                    position += 1
            while value == arr[position]:
                position += 1
            arr[position], value = value, arr[position]
            yield ('write', position, position)
