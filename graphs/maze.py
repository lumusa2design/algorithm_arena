import random
from collections import deque


def generate_maze(size=15, seed=0):
    if size < 5 or size % 2 == 0:
        raise ValueError('El tamano debe ser impar y al menos 5')
    rng = random.Random(seed)
    walls = [[1] * size for _ in range(size)]
    start = (1, 1)
    walls[1][1] = 0
    stack, visited = [start], {start}
    while stack:
        row, col = stack[-1]
        candidates = [(row + dr * 2, col + dc * 2, dr, dc) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))
                      if 1 <= row + dr * 2 < size - 1 and 1 <= col + dc * 2 < size - 1
                      and (row + dr * 2, col + dc * 2) not in visited]
        if not candidates:
            stack.pop()
            continue
        nr, nc, dr, dc = rng.choice(candidates)
        walls[row + dr][col + dc] = walls[nr][nc] = 0
        visited.add((nr, nc))
        stack.append((nr, nc))
    return walls


def maze_bfs(maze):
    size = len(maze)
    start, target = (1, 1), (size - 2, size - 2)
    frontier, parents = deque([start]), {start: None}
    visited = set()
    while frontier:
        node = frontier.popleft()
        visited.add(node)
        yield {'visited': set(visited), 'current': node, 'path': [], 'message': f'Visita {node}'}
        if node == target:
            path = []
            while node is not None:
                path.append(node)
                node = parents[node]
            yield {'visited': set(visited), 'current': target, 'path': path[::-1], 'done': True, 'message': 'Camino minimo encontrado'}
            return
        row, col = node
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nxt = row + dr, col + dc
            if 0 <= nxt[0] < size and 0 <= nxt[1] < size and not maze[nxt[0]][nxt[1]] and nxt not in parents:
                parents[nxt] = node
                frontier.append(nxt)
    yield {'visited': set(visited), 'current': None, 'path': [], 'done': True, 'message': 'No se encontro camino'}


def maze_dfs(maze):
    size = len(maze)
    start, target = (1, 1), (size - 2, size - 2)
    frontier, parents = [start], {start: None}
    visited = set()
    while frontier:
        node = frontier.pop()
        visited.add(node)
        yield {'visited': set(visited), 'current': node, 'path': [], 'message': f'Visita {node}'}
        if node == target:
            path = []
            while node is not None:
                path.append(node)
                node = parents[node]
            yield {'visited': set(visited), 'current': target, 'path': path[::-1], 'done': True, 'message': 'Camino encontrado con DFS'}
            return
        row, col = node
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nxt = row + dr, col + dc
            if 0 <= nxt[0] < size and 0 <= nxt[1] < size and not maze[nxt[0]][nxt[1]] and nxt not in parents:
                parents[nxt] = node
                frontier.append(nxt)
    yield {'visited': set(visited), 'current': None, 'path': [], 'done': True, 'message': 'No se encontro camino'}
