from sorting.counting_sort import counting_sort
from sorting.run_aware_sort import run_aware_sort
from sorting.three_way_quick_sort import three_way_quick_sort
from sorting.tim_sort import tim_sort
from sorting.parallel_sort import parallel_sort


def choose_strategy(n, duplicate_ratio, disorder, can_count):
    if can_count and (n < 1000 or duplicate_ratio > 0.25 or n > 100000):
        return 'counting', counting_sort
    if disorder < 0.05:
        return 'natural', run_aware_sort
    if duplicate_ratio > 0.30:
        return 'three_way', three_way_quick_sort
    if n > 1000000:
        return 'parallel', parallel_sort
    return 'tim', tim_sort


def adaptive_sort(arr):
    n = len(arr)
    if n < 2:
        return
    duplicate_ratio = 1 - len(set(arr)) / n
    disorder = sum(arr[i] < arr[i - 1] for i in range(1, n)) / (n - 1)
    can_count = all(isinstance(value, int) for value in arr) and max(arr) - min(arr) <= n * 10
    strategy, algorithm = choose_strategy(n, duplicate_ratio, disorder, can_count)
    yield ('strategy_' + strategy, 0, 0)
    yield from algorithm(arr)
