import pygame
import math
import json
import tkinter as tk
from tkinter import filedialog

from ui import Button
from graphs.bfs import bfs
from graphs.dfs import dfs
from graphs.dijkstra import dijkstra
from graphs.bellman_ford import bellman_ford
from graphs.bidirectional_search import bidirectional_search
from graphs.a_star import a_star
from graphs.floyd_warshall import floyd_warshall
from graphs.johnson import johnson
from graphs.beam_search import beam_search
from modes.graph_visualizer import run_graph_visualization

NODE_RADIUS = 20
UI_X = 600

def dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])

def run_graph_editor(screen):
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("consolas", 18)
    small = pygame.font.SysFont("consolas", 14)

    tk_root = tk.Tk()
    tk_root.withdraw()
    tk_root.attributes("-topmost", True)
    tk_root.attributes("-topmost", False)

    graph = {}
    positions = {}
    next_id = 0

    selected = None
    start_node = None
    target_node = None
    directed = False

    dragging_node = False
    drag_offset = (0.0, 0.0)

    input_weight = False
    weight_buffer = ""
    pending_edge = None

    zoom = 1.0
    offset = [0.0, 0.0]
    dragging_view = False
    last_mouse = (0, 0)

    algorithms = [
        ("BFS", bfs),
        ("DFS", dfs),
        ("Dijkstra", dijkstra),
        ("Bellman-Ford", bellman_ford),
        ("Bidireccional", bidirectional_search),
        ("A*", a_star),
        ("Floyd-Warshall", floyd_warshall),
        ("Johnson", johnson),
        ("Busqueda haz", beam_search)
    ]
    algo_index = 0

    btn_algo = Button((620, 20, 160, 40), algorithms[algo_index][0])
    btn_run = Button((620, 70, 160, 40), "Ejecutar")
    btn_save = Button((620, 120, 160, 40), "Guardar como")
    btn_load = Button((620, 170, 160, 40), "Cargar")
    btn_back = Button((620, 220, 160, 40), "Volver")
    btn_direction = Button((620, 270, 160, 40), "No dirigido")

    explanation = ("Izq: nodo / mover\nDer: conectar\nRueda: zoom\nMedio: mover vista\nS: inicio | D: destino\nSupr: borrar nodo")

    def node_screen_radius():
        return max(6, int(NODE_RADIUS * zoom))

    def world_from_screen(p):
        return ((p[0] - offset[0]) / zoom, (p[1] - offset[1]) / zoom)

    def screen_from_world(p):
        return (int(p[0] * zoom + offset[0]), int(p[1] * zoom + offset[1]))

    def pick_node(screen_pos):
        r = node_screen_radius()
        for n, pos_w in positions.items():
            pos_s = screen_from_world(pos_w)
            if dist(pos_s, screen_pos) <= r:
                return n
        return None

    def delete_node(n):
        nonlocal selected, start_node, target_node
        graph.pop(n, None)
        positions.pop(n, None)
        for u in graph:
            graph[u] = [(v, w) for (v, w) in graph[u] if v != n]
        if selected == n:
            selected = None
        if start_node == n:
            start_node = None
        if target_node == n:
            target_node = None

    def save_graph_as():
        path = filedialog.asksaveasfilename(
            title="Guardar grafo como",
            defaultextension=".json",
            filetypes=[("Graph files", "*.json")]
        )
        if not path:
            return

        data = {
            "graph": {str(k): v for k, v in graph.items()},
            "positions": {str(k): [float(p[0]), float(p[1])] for k, p in positions.items()},
            "start": start_node,
            "target": target_node,
            "directed": directed,
            "next_id": next_id
        }

        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

        pygame.event.clear()

    def load_graph_from():
        nonlocal graph, positions, start_node, target_node, next_id, selected, directed

        path = filedialog.askopenfilename(
            title="Cargar grafo",
            filetypes=[("Graph files", "*.json")]
        )
        if not path:
            return

        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)

        graph = {int(k): v for k, v in data.get("graph", {}).items()}
        positions = {int(k): (float(v[0]), float(v[1])) for k, v in data.get("positions", {}).items()}
        start_node = data.get("start")
        target_node = data.get("target")
        directed = bool(data.get("directed", False))
        btn_direction.text = "Dirigido" if directed else "No dirigido"
        next_id = int(data.get("next_id", 0))
        selected = None

        pygame.event.clear()

    running = True
    while running:
        clock.tick(60)
        mouse = pygame.mouse.get_pos()
        screen.fill((20, 20, 20))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.MOUSEWHEEL:
                zoom = min(2.5, max(0.3, zoom + event.y * 0.1))

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 2:
                    dragging_view = True
                    last_mouse = event.pos

                if btn_back.clicked(event.pos):
                    return

                if btn_algo.clicked(event.pos):
                    algo_index = (algo_index + 1) % len(algorithms)
                    btn_algo.text = algorithms[algo_index][0]

                if btn_direction.clicked(event.pos):
                    directed = not directed
                    if not directed:
                        for u, edges in list(graph.items()):
                            for v, weight in list(edges):
                                graph.setdefault(v, [])
                                if not any(other == u and w == weight for other, w in graph[v]):
                                    graph[v].append((u, weight))
                    btn_direction.text = "Dirigido" if directed else "No dirigido"

                if btn_run.clicked(event.pos) and start_node is not None:
                    selected_algorithm = algorithms[algo_index][1]
                    if selected_algorithm in (dijkstra, a_star) and any(w < 0 for edges in graph.values() for _, w in edges):
                        explanation = "Este metodo necesita\npesos no negativos"
                    elif selected_algorithm is bidirectional_search and directed:
                        explanation = "Busqueda bidireccional:\nusa grafo no dirigido"
                    elif selected_algorithm in (bidirectional_search, a_star, beam_search) and target_node is None:
                        explanation = "Selecciona destino con D"
                    else:
                        if selected_algorithm is bidirectional_search:
                            selected_algorithm = lambda g, s: bidirectional_search(g, s, target_node)
                        elif selected_algorithm is a_star:
                            selected_algorithm = lambda g, s: a_star(g, s, target_node, positions)
                        elif selected_algorithm is beam_search:
                            selected_algorithm = lambda g, s: beam_search(g, s, target_node, positions, width=2)
                        run_graph_visualization(screen, selected_algorithm, graph, positions, start_node, target_node, directed)

                if btn_save.clicked(event.pos):
                    save_graph_as()

                if btn_load.clicked(event.pos):
                    load_graph_from()

                if event.pos[0] >= UI_X:
                    continue

                if event.button == 1:
                    hit = pick_node(event.pos)
                    if hit is not None:
                        selected = hit
                        dragging_node = True
                        wp = world_from_screen(event.pos)
                        pos = positions[selected]
                        drag_offset = (pos[0] - wp[0], pos[1] - wp[1])
                    else:
                        wp = world_from_screen(event.pos)
                        positions[next_id] = wp
                        graph[next_id] = []
                        selected = next_id
                        next_id += 1

                if event.button == 3 and not input_weight:
                    hit = pick_node(event.pos)
                    if hit is not None and selected is not None and hit != selected:
                        input_weight = True
                        weight_buffer = ""
                        pending_edge = (selected, hit)

            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    dragging_node = False
                if event.button == 2:
                    dragging_view = False

            if event.type == pygame.MOUSEMOTION:
                if dragging_view:
                    dx = event.pos[0] - last_mouse[0]
                    dy = event.pos[1] - last_mouse[1]
                    offset[0] += dx
                    offset[1] += dy
                    last_mouse = event.pos

                if dragging_node and selected is not None:
                    wp = world_from_screen(event.pos)
                    positions[selected] = (wp[0] + drag_offset[0], wp[1] + drag_offset[1])

            if event.type == pygame.KEYDOWN:
                if input_weight:
                    if event.key == pygame.K_RETURN:
                        w = int(weight_buffer) if weight_buffer.lstrip('-').isdigit() else 1
                        u, v = pending_edge
                        graph.setdefault(u, []).append((v, w))
                        if not directed:
                            graph.setdefault(v, []).append((u, w))
                        input_weight = False
                        pending_edge = None
                        weight_buffer = ""
                    elif event.key == pygame.K_BACKSPACE:
                        weight_buffer = weight_buffer[:-1]
                    elif event.unicode.isdigit():
                        weight_buffer += event.unicode
                    elif event.unicode == '-' and not weight_buffer:
                        weight_buffer = '-'
                else:
                    if event.key == pygame.K_s and selected is not None:
                        start_node = selected
                    if event.key == pygame.K_d and selected is not None:
                        target_node = selected
                    if event.key in (pygame.K_DELETE, pygame.K_BACKSPACE) and selected is not None:
                        delete_node(selected)

        for u, edges in graph.items():
            for v, w in edges:
                pygame.draw.line(
                    screen,
                    (100, 100, 100),
                    screen_from_world(positions[u]),
                    screen_from_world(positions[v]),
                    2
                )
                if directed:
                    ax, ay = screen_from_world(positions[u])
                    bx, by = screen_from_world(positions[v])
                    angle = math.atan2(by - ay, bx - ax)
                    tip_x = bx - node_screen_radius() * math.cos(angle)
                    tip_y = by - node_screen_radius() * math.sin(angle)
                    arrow = [(tip_x, tip_y),
                             (tip_x - 12 * math.cos(angle - 0.45), tip_y - 12 * math.sin(angle - 0.45)),
                             (tip_x - 12 * math.cos(angle + 0.45), tip_y - 12 * math.sin(angle + 0.45))]
                    pygame.draw.polygon(screen, (150, 150, 150), arrow)
                mx = (positions[u][0] + positions[v][0]) / 2
                my = (positions[u][1] + positions[v][1]) / 2
                screen.blit(
                    small.render(str(w), True, (220, 220, 220)),
                    screen_from_world((mx, my))
                )

        r = node_screen_radius()
        for n, pos in positions.items():
            if n == start_node:
                color = (255, 200, 100)
            elif n == target_node:
                color = (255, 100, 100)
            elif n == selected:
                color = (90, 255, 140)
            else:
                color = (180, 180, 180)

            x, y = screen_from_world(pos)
            pygame.draw.circle(screen, color, (x, y), r)
            pygame.draw.circle(screen, (40, 40, 40), (x, y), r, 2)
            lbl = font.render(str(n), True, (0, 0, 0))
            screen.blit(lbl, lbl.get_rect(center=(x, y)))

        pygame.draw.rect(screen, (25, 25, 25), (UI_X, 0, 200, 600))
        pygame.draw.line(screen, (80, 80, 80), (UI_X, 0), (UI_X, 600), 2)

        y = 330
        for line in explanation.split("\n"):
            screen.blit(small.render(line, True, (220, 220, 220)), (620, y))
            y += 22

        if input_weight:
            pygame.draw.rect(screen, (25, 25, 25), (180, 260, 440, 80))
            pygame.draw.rect(screen, (90, 90, 90), (180, 260, 440, 80), 2)
            screen.blit(
                font.render(f"Peso: {weight_buffer}", True, (255, 255, 255)),
                (200, 290)
            )

        btn_algo.draw(screen, font, mouse)
        btn_run.draw(screen, font, mouse)
        btn_save.draw(screen, font, mouse)
        btn_load.draw(screen, font, mouse)
        btn_back.draw(screen, font, mouse)
        btn_direction.draw(screen, small, mouse)

        pygame.display.flip()
