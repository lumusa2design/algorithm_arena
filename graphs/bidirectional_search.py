from collections import deque


def bidirectional_search(graph, start, target):
    """Find a shortest path by edge count in an undirected graph."""
    if start not in graph or target not in graph:
        raise ValueError('Los nodos deben existir en el grafo')
    parents = [{start: None}, {target: None}]
    frontiers = [deque([start]), deque([target])]
    if start == target:
        yield {'algo': 'Busqueda bidireccional', 'action': 'path', 'path': [start]}
        return
    while all(frontiers):
        for side in (0, 1):
            for _ in range(len(frontiers[side])):
                node = frontiers[side].popleft()
                yield {'algo': 'Busqueda bidireccional', 'action': 'visit', 'node': node,
                       'visited': set(parents[0]) | set(parents[1]),
                       'queue': [list(frontiers[0]), list(frontiers[1])]}
                for neighbor, _ in graph[node]:
                    yield {'algo': 'Busqueda bidireccional', 'action': 'edge', 'edge': (node, neighbor)}
                    if neighbor in parents[side]:
                        continue
                    parents[side][neighbor] = node
                    frontiers[side].append(neighbor)
                    if neighbor in parents[1 - side]:
                        path_left, cursor = [], neighbor
                        while cursor is not None:
                            path_left.append(cursor)
                            cursor = parents[0][cursor]
                        path = list(reversed(path_left))
                        cursor = parents[1][neighbor]
                        while cursor is not None:
                            path.append(cursor)
                            cursor = parents[1][cursor]
                        yield {'algo': 'Busqueda bidireccional', 'action': 'path', 'path': path}
                        return
    yield {'algo': 'Busqueda bidireccional', 'action': 'no_path', 'path': []}
