import pygame
from ui import Button
from graphs.maze import generate_maze, maze_bfs, maze_dfs

ALGORITHMS = {'BFS': maze_bfs, 'DFS': maze_dfs}


def run_maze_mode(screen):
    clock = pygame.time.Clock()
    font = pygame.font.SysFont('consolas', 20)
    small = pygame.font.SysFont('consolas', 15)
    seed, selected, playing = 0, 0, False
    names = list(ALGORITHMS)
    maze = generate_maze(seed=seed)
    steps = list(ALGORITHMS[names[selected]](maze))
    position = 0
    buttons = {'back': Button((20, 20, 120, 40), 'Volver'),
               'kind': Button((520, 135, 220, 40), names[0]),
               'new': Button((520, 190, 220, 40), 'Nuevo laberinto'),
               'prev': Button((520, 245, 220, 40), '<- Paso'),
               'next': Button((520, 300, 220, 40), 'Paso ->'),
               'play': Button((520, 355, 220, 40), 'Reproducir')}
    while True:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
            if event.type != pygame.MOUSEBUTTONDOWN:
                continue
            if buttons['back'].clicked(event.pos):
                return
            if buttons['kind'].clicked(event.pos):
                selected = (selected + 1) % len(names)
                buttons['kind'].text = names[selected]
                steps, position, playing = list(ALGORITHMS[names[selected]](maze)), 0, False
            if buttons['new'].clicked(event.pos):
                seed += 1
                maze = generate_maze(seed=seed)
                steps, position, playing = list(ALGORITHMS[names[selected]](maze)), 0, False
            if buttons['prev'].clicked(event.pos):
                position, playing = max(0, position - 1), False
            if buttons['next'].clicked(event.pos):
                position, playing = min(len(steps) - 1, position + 1), False
            if buttons['play'].clicked(event.pos):
                playing = not playing
        if playing:
            position = min(len(steps) - 1, position + 1)
            if position == len(steps) - 1:
                playing = False
        state = steps[position]
        screen.fill((20, 20, 20))
        screen.blit(font.render('Laberinto', True, (255, 255, 255)), (325, 30))
        for row in range(len(maze)):
            for col in range(len(maze)):
                cell = (row, col)
                color = (45, 50, 55) if maze[row][col] else (210, 210, 210)
                if cell in state['visited']:
                    color = (230, 160, 80)
                if cell in state['path']:
                    color = (80, 220, 130)
                if cell == (1, 1):
                    color = (80, 150, 255)
                if cell == (len(maze) - 2, len(maze) - 2):
                    color = (230, 85, 100)
                pygame.draw.rect(screen, color, (80 + col * 25, 115 + row * 25, 24, 24))
        screen.blit(small.render(state['message'], True, (230, 230, 230)), (500, 430))
        buttons['play'].text = 'Pausar' if playing else 'Reproducir'
        for button in buttons.values():
            button.draw(screen, small, pygame.mouse.get_pos())
        pygame.display.flip()
