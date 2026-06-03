def three_way_quick_sort(arr):
    yield from _sort(arr, 0, len(arr) - 1)


def _sort(arr, low, high):
    if low >= high:
        return
    pivot = arr[low]
    left, index, right = low, low, high
    while index <= right:
        yield ("pivot", index, index)
        if arr[index] < pivot:
            if left != index:
                arr[left], arr[index] = arr[index], arr[left]
                yield ("swap", left, index)
            left += 1
            index += 1
        elif arr[index] > pivot:
            if right != index:
                arr[right], arr[index] = arr[index], arr[right]
                yield ("swap", right, index)
            right -= 1
        else:
            index += 1
    yield from _sort(arr, low, left - 1)
    yield from _sort(arr, right + 1, high)
