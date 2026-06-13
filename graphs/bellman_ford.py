def bellman_ford(graph, start):
    """Yield successful relaxations and detect reachable negative cycles."""
    distances = {node: float('inf') for node in graph}
    previous = {node: None for node in graph}
    distances[start] = 0
    edges = [(u, v, weight) for u, neighbours in graph.items() for v, weight in neighbours]
    for _ in range(max(0, len(graph) - 1)):
        changed = False
        for u, v, weight in edges:
            if distances[u] != float('inf') and distances[u] + weight < distances[v]:
                distances[v] = distances[u] + weight
                previous[v] = u
                changed = True
                yield {'algo': 'Bellman-Ford', 'action': 'relax', 'edge': (u, v, weight),
                       'dist': dict(distances), 'prev': dict(previous),
                       'seen': {n for n, d in distances.items() if d != float('inf')}}
        if not changed:
            break
    negative_cycle = any(distances[u] != float('inf') and distances[u] + weight < distances[v]
                         for u, v, weight in edges)
    yield {'algo': 'Bellman-Ford', 'action': 'negative_cycle' if negative_cycle else 'complete',
           'dist': dict(distances), 'prev': dict(previous),
           'seen': {n for n, d in distances.items() if d != float('inf')}}
