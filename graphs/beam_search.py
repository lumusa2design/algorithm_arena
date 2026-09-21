import math


def beam_search(graph, start, target, positions, width=2):
    if width < 1:
        raise ValueError('La anchura debe ser positiva')
    frontier = [(start, [start])]
    visited = {start}
    while frontier:
        candidates = []
        for node, path in frontier:
            yield {'algo': 'Busqueda haz', 'action': 'visit', 'node': node,
                   'visited': set(visited), 'queue': [entry[0] for entry in frontier]}
            if node == target:
                yield {'algo': 'Busqueda haz', 'action': 'path', 'path': path}
                return
            for neighbor, _ in graph[node]:
                yield {'algo': 'Busqueda haz', 'action': 'edge', 'edge': (node, neighbor)}
                if neighbor not in visited:
                    candidates.append((neighbor, path + [neighbor]))
                    visited.add(neighbor)
        candidates.sort(key=lambda item: math.dist(positions[item[0]], positions[target]))
        frontier = candidates[:width]
    yield {'algo': 'Busqueda haz', 'action': 'no_path', 'path': []}
