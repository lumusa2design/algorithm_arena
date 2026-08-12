import heapq


def johnson(graph, start):
    nodes = list(graph)
    edges = [(u, v, w) for u, adj in graph.items() for v, w in adj]
    potential = {node: 0 for node in nodes}
    for _ in range(max(0, len(nodes) - 1)):
        changed = False
        for u, v, weight in edges:
            if potential[u] + weight < potential[v]:
                potential[v] = potential[u] + weight
                changed = True
        if not changed:
            break
    if any(potential[u] + weight < potential[v] for u, v, weight in edges):
        yield {'algo': 'Johnson', 'action': 'negative_cycle'}
        return
    matrix = {u: {v: float('inf') for v in nodes} for u in nodes}
    predecessors = {u: {v: None for v in nodes} for u in nodes}
    for source in nodes:
        dist = {node: float('inf') for node in nodes}
        dist[source] = 0
        heap, counter = [(0, 0, source)], 0
        while heap:
            distance, _, u = heapq.heappop(heap)
            if distance != dist[u]:
                continue
            matrix[source][u] = distance - potential[source] + potential[u]
            yield {'algo': 'Johnson', 'action': 'matrix', 'cell': (source, u, source),
                   'dist': dict(matrix[start]), 'prev': dict(predecessors[start]),
                   'matrix': {v: dict(row) for v, row in matrix.items()}}
            for v, weight in graph[u]:
                candidate = distance + weight + potential[u] - potential[v]
                if candidate < dist[v]:
                    dist[v] = candidate
                    predecessors[source][v] = u
                    counter += 1
                    heapq.heappush(heap, (candidate, counter, v))
    yield {'algo': 'Johnson', 'action': 'complete', 'dist': dict(matrix[start]),
           'prev': dict(predecessors[start]), 'matrix': matrix}
