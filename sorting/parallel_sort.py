from concurrent.futures import ProcessPoolExecutor
import heapq


def parallel_sort(arr):
    n = len(arr)
    if n < 2:
        return
    workers = min(4, n)
    chunk_size = (n + workers - 1) // workers
    chunks = [arr[i:i + chunk_size] for i in range(0, n, chunk_size)]
    yield ('strategy_parallel', 0, 0)
    with ProcessPoolExecutor(max_workers=workers) as executor:
        ordered_chunks = list(executor.map(sorted, chunks))
    position = 0
    for chunk in ordered_chunks:
        for value in chunk:
            arr[position] = value
            yield ('write', position, position)
            position += 1
    merged = list(heapq.merge(*ordered_chunks))
    for position, value in enumerate(merged):
        arr[position] = value
        yield ('write', position, position)
