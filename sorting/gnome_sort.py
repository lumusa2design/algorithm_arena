def gnome_sort(arr):
    i = 1
    while i < len(arr):
        yield ("compare", i - 1, i)
        if arr[i - 1] <= arr[i]:
            i += 1
        else:
            arr[i - 1], arr[i] = arr[i], arr[i - 1]
            yield ("swap", i - 1, i)
            i = max(1, i - 1)
