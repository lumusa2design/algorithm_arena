from sorting.counting_sort import counting_sort
from sorting.run_aware_sort import run_aware_sort
from sorting.three_way_quick_sort import three_way_quick_sort
from sorting.tim_sort import tim_sort


def adaptive_sort(arr):
    n = len(arr)
    if n < 2:
        return
    duplicate_ratio = 1 - len(set(arr)) / n
    disorder = sum(arr[i] < arr[i - 1] for i in range(1, n)) / (n - 1)
    can_count = all(isinstance(value, int) for value in arr) and max(arr) - min(arr) <= n * 10
    if can_count and (n < 1000 or duplicate_ratio > 0.25 or n > 100000):
        strategy, algorithm = 'counting', counting_sort
    elif disorder < 0.05:
        strategy, algorithm = 'natural', run_aware_sort
    elif duplicate_ratio > 0.30:
        strategy, algorithm = 'three_way', three_way_quick_sort
    else:
        strategy, algorithm = 'tim', tim_sort
    yield ('strategy_' + strategy, 0, 0)
    yield from algorithm(arr)
