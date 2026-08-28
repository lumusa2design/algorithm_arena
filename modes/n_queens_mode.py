import pygame
from ui import Button
from search.n_queens import n_queens


def run_n_queens_mode(screen):
    clock = pygame.time.Clock()
    font = pygame.font.SysFont('consolas', 20)
    small = pygame.font.SysFont('consolas', 15)
    size, playing = 4, False
    generator = n_queens(size)
    history = [{'columns': (-1,) * size, 'action': 'start', 'count': 0, 'row': -1, 'col': -1}]
    index = 0
    buttons = {'back': Button((20, 20, 120, 40), 'Volver'),
               'size': Button((560, 140, 180, 40), 'Tamano: 4'),
               'prev': Button((555, 215, 180, 40), '<- Paso'),
               'next': Button((555, 265, 180, 40), 'Paso ->'),
               'play': Button((555, 315, 180, 40), 'Reproducir')}
    def advance():
        nonlocal index, playing
        if index + 1 < len(history):
            index += 1
        elif history[-1]['action'] != 'done':
            history.append(next(generator))
            index += 1
        else:
            playing = False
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
            if buttons['size'].clicked(event.pos):
                size = 4 if size == 8 else size + 1
                buttons['size'].text = f'Tamano: {size}'
                generator, playing = n_queens(size), False
                history = [{'columns': (-1,) * size, 'action': 'start', 'count': 0, 'row': -1, 'col': -1}]
                index = 0
            if buttons['prev'].clicked(event.pos):
                playing = False
                index = max(0, index - 1)
            if buttons['next'].clicked(event.pos):
                playing = False
                advance()
            if buttons['play'].clicked(event.pos):
                playing = not playing
        if playing:
            for _ in range(5):
                advance()
                if not playing:
                    break
        state = history[index]
        screen.fill((20, 20, 20))
        screen.blit(font.render('N reinas: backtracking', True, (255, 255, 255)), (220, 30))
        cell = 400 // size
        for row in range(size):
            for col in range(size):
                color = (220, 220, 210) if (row + col) % 2 == 0 else (85, 110, 125)
                if (row, col) == (state['row'], state['col']):
                    color = (220, 155, 75)
                rect = pygame.Rect(60 + col * cell, 110 + row * cell, cell, cell)
                pygame.draw.rect(screen, color, rect)
                if state['columns'][row] == col:
                    queen = font.render('Q', True, (40, 35, 40))
                    screen.blit(queen, queen.get_rect(center=rect.center))
        screen.blit(small.render(f"Soluciones: {state['count']}", True, (230, 230, 230)), (555, 390))
        labels = {'place': 'Coloca reina', 'remove': 'Retrocede', 'solution': 'Solucion encontrada',
                  'done': 'Busqueda terminada', 'start': 'Preparado'}
        screen.blit(small.render(labels[state['action']], True, (230, 230, 230)), (555, 420))
        buttons['play'].text = 'Pausar' if playing else 'Reproducir'
        for button in buttons.values():
            button.draw(screen, small, pygame.mouse.get_pos())
        pygame.display.flip()
