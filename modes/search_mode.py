import random
import pygame

from search.linear_search import linear_search
from search.sentinel_search import sentinel_search
from search.fibonacci_search import fibonacci_search
from search.ternary_search import ternary_search
from search.interpolation_search import interpolation_search
from search.exponential_search import exponential_search
from search.jump_search import jump_search
from search.binary_search import binary_search
from ui import Button, choose_from_list

ALGORITHMS = {
    'Busqueda lineal': linear_search,
    'Busqueda con centinela': sentinel_search,
    'Busqueda binaria': binary_search,
    'Busqueda por saltos': jump_search,
    'Busqueda exponencial': exponential_search,
    'Busqueda interpolada': interpolation_search,
    'Busqueda ternaria': ternary_search,
    'Busqueda Fibonacci': fibonacci_search,
}


def run_search_mode(screen):
    clock = pygame.time.Clock()
    font = pygame.font.SysFont('consolas', 20)
    small = pygame.font.SysFont('consolas', 16)
    names = list(ALGORITHMS)
    selected = 0
    values = sorted(random.sample(range(1, 100), 20))
    target_text = str(values[len(values) // 2])
    steps = []
    position = -1
    buttons = {
        'back': Button((20, 20, 120, 40), 'Volver'),
        'algorithm': Button((190, 90, 300, 40), names[0]),
        'new': Button((510, 90, 200, 40), 'Nuevos datos'),
        'start': Button((300, 195, 200, 40), 'Buscar'),
        'prev': Button((200, 520, 160, 40), '<- Paso'),
        'next': Button((440, 520, 160, 40), 'Paso ->'),
    }
    while True:
        clock.tick(60)
        mouse = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_PAGEUP, pygame.K_PAGEDOWN):
                    selected = (selected + (-1 if event.key == pygame.K_PAGEUP else 1)) % len(names)
                    buttons['algorithm'].text = names[selected]
                    steps, position = [], -1
                    continue
                if event.key == pygame.K_BACKSPACE:
                    target_text = target_text[:-1]
                    steps, position = [], -1
                elif event.unicode.isdigit() and len(target_text) < 3:
                    target_text += event.unicode
                    steps, position = [], -1
            if event.type == pygame.MOUSEBUTTONDOWN:
                if buttons['back'].clicked(event.pos):
                    return
                if buttons['algorithm'].clicked(event.pos):
                    selected = choose_from_list(screen, names, selected)
                    buttons['algorithm'].text = names[selected]
                    steps, position = [], -1
                if buttons['new'].clicked(event.pos):
                    values = sorted(random.sample(range(1, 100), 20))
                    steps, position = [], -1
                if buttons['start'].clicked(event.pos) and target_text:
                    steps = list(ALGORITHMS[names[selected]](values, int(target_text)))
                    position = 0
                if buttons['prev'].clicked(event.pos) and position > 0:
                    position -= 1
                if buttons['next'].clicked(event.pos) and position + 1 < len(steps):
                    position += 1

        screen.fill((20, 20, 20))
        screen.blit(font.render('Busqueda en listas', True, (255, 255, 255)), (280, 35))
        screen.blit(small.render('Re Pag / Av Pag: cambiar algoritmo', True, (180, 180, 180)), (410, 135))
        screen.blit(small.render('Escribe un numero y pulsa Buscar: ' + (target_text or '_'), True, (230, 230, 230)), (180, 155))
        current = steps[position] if position >= 0 else None
        for i, value in enumerate(values):
            x = 20 + (i % 10) * 77
            y = 270 + (i // 10) * 90
            color = (65, 65, 70)
            if current and current[1] <= i <= current[2]:
                color = (55, 85, 125)
            if current and i == current[0]:
                color = (65, 180, 100) if current[3] == 'found' else (220, 100, 70)
            pygame.draw.rect(screen, color, (x, y, 65, 48), border_radius=5)
            label = font.render(str(value), True, (255, 255, 255))
            screen.blit(label, label.get_rect(center=(x + 32, y + 24)))
            screen.blit(small.render(str(i), True, (170, 170, 170)), (x + 25, y + 51))
        status = 'Introduce un valor y pulsa Buscar'
        if current:
            status = {'compare': 'Comprueba la posicion ' + str(current[0]),
                      'found': 'Encontrado en la posicion ' + str(current[0]),
                      'not_found': 'No encontrado'}[current[3]]
        screen.blit(small.render(status, True, (235, 235, 235)), (200, 470))
        for button in buttons.values():
            button.draw(screen, small, mouse)
        pygame.display.flip()
