import pygame
import math
from ui import Button

GRAY = (180, 180, 180)
YELLOW = (255, 220, 120)
GREEN = (90, 255, 140)
BLUE = (120, 160, 255)
RED = (255, 80, 80)

def run_graph_visualization(screen, algorithm, graph, positions, start, target, directed=False):
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("consolas", 18)
    small = pygame.font.SysFont("consolas", 14)

    gen = algorithm(graph, start)

    visited = set()
    seen = set()
    visit_order = []
    seen_order = []

    dist = {}
    prev = {}
    matrix = {}
    container = []
    active_edge = None
    shortest_path = []
    algo = ""
    negative_cycle = False

    explanation = "Pulsa Paso -> para avanzar"

    zoom = 1.0
    offset = [0, 0]
    dragging = False
    last_mouse = (0, 0)

    btn_next = Button((440, 540, 160, 40), "Paso ->")
    btn_back = Button((20, 20, 120, 40), "Volver")

    def transform(p):
        return int(p[0] * zoom + offset[0]), int(p[1] * zoom + offset[1])

    running = True
    while running:
        clock.tick(60)
        mouse = pygame.mouse.get_pos()
        screen.fill((20, 20, 20))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button in (2, 3):
                    dragging = True
                    last_mouse = event.pos

                if btn_back.clicked(event.pos):
                    return

                if btn_next.clicked(event.pos):
                    try:
                        data = next(gen)
                        algo = data.get("algo", algo)

                        visited = data.get("visited", visited)
                        seen = data.get("seen", seen)
                        dist = data.get("dist", dist)
                        prev = data.get("prev", prev)
                        matrix = data.get("matrix", matrix)

                        if "queue" in data:
                            container = data["queue"]
                            explanation = "Cola (BFS)"
                        elif "stack" in data:
                            container = data["stack"]
                            explanation = "Pila (DFS)"
                        elif "pq" in data:
                            container = data["pq"]
                            explanation = "Cola de prioridad (Dijkstra)"

                        if data["action"] == "visit":
                            n = data["node"]
                            if n not in visit_order:
                                visit_order.append(n)
                            explanation = f"{algo}: visitando nodo {n}"
                            active_edge = None

                        if data["action"] == "edge":
                            u, v = data["edge"]
                            if v not in seen_order:
                                seen_order.append(v)
                            explanation = f"{algo}: explorando {u} → {v}"
                            active_edge = (u, v)

                        if data["action"] == "relax":
                            u, v, w = data["edge"]
                            if v not in seen_order:
                                seen_order.append(v)
                            explanation = f"{algo}: relajando {u} → {v} (peso {w})"
                            active_edge = (u, v)

                        if data["action"] == "negative_cycle":
                            negative_cycle = True
                            explanation = "Ciclo negativo alcanzable: no hay camino minimo definido"
                        if data["action"] == "complete":
                            explanation = f"{algo}: distancias calculadas"
                        if data["action"] == "matrix":
                            i, j, k = data['cell']
                            explanation = (f"Floyd-Warshall: mejora distancia {i} -> {j} usando {k}"
                                           if algo == 'Floyd-Warshall' else f"Johnson: distancia desde {i} hasta {j}")
                        if data["action"] == "path":
                            shortest_path = data["path"]
                            explanation = "Camino encontrado: " + " -> ".join(map(str, shortest_path))
                        if data["action"] == "no_path":
                            explanation = "No se encontro camino con el metodo elegido"

                    except StopIteration:
                        if negative_cycle:
                            explanation = "Ciclo negativo alcanzable: no hay camino minimo definido"
                        elif algo in ("Dijkstra", "Bellman-Ford", "A*", "Floyd-Warshall", "Johnson") and target is not None and dist.get(target, float("inf")) == float("inf"):
                            shortest_path = []
                            explanation = "Destino no alcanzable desde el nodo de inicio"
                        elif algo in ("Dijkstra", "Bellman-Ford", "A*", "Floyd-Warshall", "Johnson") and prev and target is not None:
                            shortest_path = []
                            cur = target
                            while cur is not None:
                                shortest_path.append(cur)
                                cur = prev.get(cur)
                            shortest_path.reverse()
                            explanation = (
                                f"{algo} terminado. "
                                f"Camino mínimo {start} → {target}: "
                                f"{' → '.join(map(str, shortest_path))}"
                            )
                        elif algo in ("Busqueda bidireccional", "Busqueda haz"):
                            explanation = ("Camino encontrado: " + " -> ".join(map(str, shortest_path))
                                           if shortest_path else "No se encontro camino con el metodo elegido")
                        else:
                            explanation = f"{algo} terminado"

            if event.type == pygame.MOUSEBUTTONUP:
                if event.button in (2, 3):
                    dragging = False

            if event.type == pygame.MOUSEMOTION and dragging:
                dx = event.pos[0] - last_mouse[0]
                dy = event.pos[1] - last_mouse[1]
                offset[0] += dx
                offset[1] += dy
                last_mouse = event.pos

            if event.type == pygame.MOUSEWHEEL:
                zoom = min(2.5, max(0.3, zoom + event.y * 0.1))

        for u, edges in graph.items():
            for v, w in edges:
                pygame.draw.line(
                    screen,
                    (100, 100, 100),
                    transform(positions[u]),
                    transform(positions[v]),
                    2
                )
                if directed:
                    ax, ay = transform(positions[u])
                    bx, by = transform(positions[v])
                    angle = math.atan2(by - ay, bx - ax)
                    tx, ty = bx - 22 * zoom * math.cos(angle), by - 22 * zoom * math.sin(angle)
                    pygame.draw.polygon(screen, (150, 150, 150), [(tx, ty),
                        (tx - 12 * math.cos(angle - 0.45), ty - 12 * math.sin(angle - 0.45)),
                        (tx - 12 * math.cos(angle + 0.45), ty - 12 * math.sin(angle + 0.45))])
                mx = (positions[u][0] + positions[v][0]) // 2
                my = (positions[u][1] + positions[v][1]) // 2
                screen.blit(
                    small.render(str(w), True, (220, 220, 220)),
                    transform((mx, my))
                )

        for i in range(len(shortest_path) - 1):
            u = shortest_path[i]
            v = shortest_path[i + 1]
            pygame.draw.line(
                screen,
                RED,
                transform(positions[u]),
                transform(positions[v]),
                5
            )

        if active_edge:
            pygame.draw.line(
                screen,
                BLUE,
                transform(positions[active_edge[0]]),
                transform(positions[active_edge[1]]),
                4
            )

        for n, pos in positions.items():
            if n in visited:
                color = GREEN
            elif n in seen:
                color = YELLOW
            else:
                color = GRAY

            x, y = transform(pos)
            pygame.draw.circle(screen, color, (x, y), int(22 * zoom))
            pygame.draw.circle(screen, (40, 40, 40), (x, y), int(22 * zoom), 2)

            lbl = font.render(str(n), True, (0, 0, 0))
            screen.blit(lbl, lbl.get_rect(center=(x, y)))

            if algo in ("Dijkstra", "Bellman-Ford", "A*", "Floyd-Warshall", "Johnson") and n in dist:
                d = dist[n]
                txt = "∞" if d == float("inf") else str(d)
                screen.blit(
                    small.render(txt, True, (255, 255, 255)),
                    (x - 10, y + int(26 * zoom))
                )

        pygame.draw.rect(screen, (25, 25, 25), (600, 0, 200, 600))
        pygame.draw.line(screen, (80, 80, 80), (600, 0), (600, 600), 2)

        y = 20
        if algo in ("Floyd-Warshall", "Johnson") and matrix:
            nodes = list(matrix)[:5]
            screen.blit(small.render("Matriz (hasta 5 nodos)", True, (255, 255, 255)), (610, y))
            y += 20
            screen.blit(small.render("    " + " ".join(str(n) for n in nodes), True, (220, 220, 220)), (610, y))
            y += 17
            for u in nodes:
                row = ["inf" if matrix[u][v] == float('inf') else str(matrix[u][v]) for v in nodes]
                screen.blit(small.render(str(u) + ": " + " ".join(row), True, (220, 220, 220)), (610, y))
                y += 17
            y += 8
        screen.blit(font.render("Estructura", True, (255, 255, 255)), (610, y))
        y += 30
        for item in container:
            screen.blit(small.render(str(item), True, (220, 220, 220)), (620, y))
            y += 16

        y += 10
        screen.blit(font.render("Vistos", True, (255, 255, 255)), (610, y))
        y += 25
        for n in seen_order:
            screen.blit(small.render(str(n), True, YELLOW), (620, y))
            y += 14

        y += 10
        screen.blit(font.render("Visitados", True, (255, 255, 255)), (610, y))
        y += 25
        for n in visit_order:
            screen.blit(small.render(str(n), True, GREEN), (620, y))
            y += 14

        pygame.draw.rect(screen, (25, 25, 25), (0, 480, 800, 120))
        pygame.draw.line(screen, (80, 80, 80), (0, 480), (800, 480), 2)
        screen.blit(small.render(explanation, True, (220, 220, 220)), (20, 500))

        btn_next.draw(screen, font, mouse)
        btn_back.draw(screen, font, mouse)

        pygame.display.flip()
