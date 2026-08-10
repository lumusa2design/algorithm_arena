def floyd_warshall(graph, start):
    nodes = list(graph)
    distances = {u: {v: float('inf') for v in nodes} for u in nodes}
    previous = {u: {v: None for v in nodes} for u in nodes}
    for node in nodes:
        distances[node][node] = 0
    for u, edges in graph.items():
        for v, weight in edges:
            if weight < distances[u][v]:
                distances[u][v] = weight
                previous[u][v] = u
    for k in nodes:
        for i in nodes:
            for j in nodes:
                candidate = distances[i][k] + distances[k][j]
                if candidate < distances[i][j]:
                    distances[i][j] = candidate
                    previous[i][j] = previous[k][j]
                    yield {'algo': 'Floyd-Warshall', 'action': 'matrix', 'cell': (i, j, k),
                           'dist': dict(distances[start]), 'prev': dict(previous[start]),
                           'matrix': {u: dict(row) for u, row in distances.items()}}
    negative = any(distances[start][node] != float('inf') and distances[node][node] < 0 for node in nodes)
    yield {'algo': 'Floyd-Warshall', 'action': 'negative_cycle' if negative else 'complete',
           'dist': dict(distances[start]), 'prev': dict(previous[start]),
           'matrix': {u: dict(row) for u, row in distances.items()}}
