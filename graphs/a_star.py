import heapq
import math


def a_star(graph, start, target, positions):
    """A* with a geometric heuristic scaled to remain admissible."""
    edges = [(u, v, weight) for u, adj in graph.items() for v, weight in adj]
    if any(weight < 0 for _, _, weight in edges):
        raise ValueError('A* requires non-negative weights')
    ratios = [weight / math.dist(positions[u], positions[v]) for u, v, weight in edges
              if math.dist(positions[u], positions[v]) > 0]
    scale = min(ratios, default=0)
    heuristic = lambda node: scale * math.dist(positions[node], positions[target])
    dist = {node: float('inf') for node in graph}
    prev = {node: None for node in graph}
    dist[start] = 0
    heap, visited, seen, seq = [(heuristic(start), 0, start)], set(), {start}, 0
    while heap:
        _, _, node = heapq.heappop(heap)
        if node in visited:
            continue
        visited.add(node)
        yield {'algo': 'A*', 'action': 'visit', 'node': node, 'visited': set(visited),
               'seen': set(seen), 'dist': dict(dist), 'prev': dict(prev), 'pq': list(heap)}
        if node == target:
            break
        for neighbor, weight in graph[node]:
            candidate = dist[node] + weight
            if candidate < dist[neighbor]:
                dist[neighbor], prev[neighbor] = candidate, node
                seen.add(neighbor)
                seq += 1
                heapq.heappush(heap, (candidate + heuristic(neighbor), seq, neighbor))
                yield {'algo': 'A*', 'action': 'relax', 'edge': (node, neighbor, weight),
                       'visited': set(visited), 'seen': set(seen), 'dist': dict(dist),
                       'prev': dict(prev), 'pq': list(heap)}
    yield {'algo': 'A*', 'action': 'complete', 'dist': dict(dist), 'prev': dict(prev),
           'visited': set(visited), 'seen': set(seen)}
