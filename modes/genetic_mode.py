import random
import pygame
from ui import Button, choose_from_list
from genetic.mutation import mutation
from genetic.one_point_crossover import one_point_crossover
from genetic.two_point_crossover import two_point_crossover
from genetic.uniform_crossover import uniform_crossover
from genetic.tournament_selection import tournament_selection
from genetic.roulette_selection import roulette_selection
from genetic.elitism import elitism
from genetic.binary_genome import binary_genome
from genetic.real_genome import real_genome
from genetic.permutation_genome import permutation_genome
from genetic.dynamic_mutation import dynamic_mutation
from genetic.real_valued import real_valued
from genetic.sudoku_genetic import sudoku_genetic
from genetic.expression_tree import expression_tree
from genetic.sudoku_mutation import sudoku_mutation

ALGORITHMS = {'Mutacion': mutation, 'Cruce de un punto': one_point_crossover, 'Cruce de dos puntos': two_point_crossover, 'Cruce uniforme': uniform_crossover, 'Seleccion torneo': tournament_selection, 'Seleccion ruleta': roulette_selection, 'Elitismo': elitism, 'Genoma binario': binary_genome, 'Genoma real': real_genome, 'Permutacion': permutation_genome, 'Mutacion dinamica': dynamic_mutation, 'Cruce real': real_valued, 'Sudoku 4x4 genetico': sudoku_genetic, 'Mutacion sudoku': sudoku_mutation, 'Arbol de expresiones': expression_tree}


def run_genetic_mode(screen):
    clock = pygame.time.Clock()
    font = pygame.font.SysFont('consolas', 20)
    small = pygame.font.SysFont('consolas', 15)
    names = list(ALGORITHMS)
    index = 0
    parents = [[random.randrange(2) for _ in range(12)] for _ in range(2)]
    steps, position, seed = [], -1, 7
    buttons = {'back': Button((20, 20, 120, 40), 'Volver'),
               'kind': Button((170, 90, 245, 40), names[0]),
               'new': Button((440, 90, 165, 40), 'Nuevos genes'),
               'run': Button((620, 90, 140, 40), 'Ejecutar'),
               'prev': Button((200, 520, 160, 40), '<- Paso'),
               'next': Button((440, 520, 160, 40), 'Paso ->')}
    while True:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
            if event.type == pygame.KEYDOWN and event.key in (pygame.K_PAGEUP, pygame.K_PAGEDOWN):
                index = (index + (-1 if event.key == pygame.K_PAGEUP else 1)) % len(names)
                buttons['kind'].text = names[index]
                steps, position = [], -1
                continue
            if event.type != pygame.MOUSEBUTTONDOWN:
                continue
            if buttons['back'].clicked(event.pos):
                return
            if buttons['kind'].clicked(event.pos):
                index = choose_from_list(screen, names, index)
                buttons['kind'].text = names[index]
                steps, position = [], -1
            if buttons['new'].clicked(event.pos):
                parents = [[random.randrange(2) for _ in range(12)] for _ in range(2)]
                seed += 1
                steps, position = [], -1
            if buttons['run'].clicked(event.pos):
                steps = list(ALGORITHMS[names[index]](parents[0], parents[1], seed))
                position = 0
            if buttons['prev'].clicked(event.pos) and position > 0:
                position -= 1
            if buttons['next'].clicked(event.pos) and position + 1 < len(steps):
                position += 1
        screen.fill((20, 20, 20))
        screen.blit(font.render('Algoritmos geneticos', True, (255, 255, 255)), (260, 25))
        screen.blit(small.render('Re Pag / Av Pag: cambiar algoritmo', True, (180, 180, 180)), (440, 140))
        state = steps[position] if position >= 0 else None
        rows = [] if names[index] in ('Sudoku 4x4 genetico', 'Mutacion sudoku', 'Arbol de expresiones') else [(0, 'Progenitor A', parents[0]), (1, 'Progenitor B', parents[1]),
                                    (2, 'Resultado', state['child'] if state else [])]
        if state and 'board' in state:
            for r in range(4):
                for c in range(4):
                    rect = pygame.Rect(300 + c * 60, 160 + r * 60, 58, 58)
                    pygame.draw.rect(screen, (80, 110, 125) if (r // 2 + c // 2) % 2 else (190, 195, 190), rect)
                    color = (25, 25, 25) if state['clues'][r][c] else (30, 70, 180)
                    label = font.render(str(state['board'][r][c]), True, color)
                    screen.blit(label, label.get_rect(center=rect.center))
        if state and 'tree' in state:
            def draw_tree(tree, x, y, spacing):
                if isinstance(tree, tuple):
                    value, left, right = tree
                    for child, child_x in ((left, x - spacing), (right, x + spacing)):
                        pygame.draw.line(screen, (150, 150, 150), (x, y), (child_x, y + 75), 2)
                        draw_tree(child, child_x, y + 75, spacing // 2)
                else:
                    value = tree
                pygame.draw.circle(screen, (80, 135, 165), (x, y), 22)
                label = font.render(str(value), True, (255, 255, 255))
                screen.blit(label, label.get_rect(center=(x, y)))
            draw_tree(state['tree'], 400, 180, 130)
        for row, label, genome in rows:
            y = 175 + row * 75
            screen.blit(small.render(label, True, (220, 220, 220)), (25, y + 10))
            for i, value in enumerate(genome):
                color = (220, 120, 70) if row == 2 and state and state['focus'] == i else (60, 110, 150)
                pygame.draw.rect(screen, color, (180 + i * 45, y, 39, 38), border_radius=4)
                label = (small if len(str(value)) > 2 else font).render(str(value), True, (255, 255, 255))
                screen.blit(label, label.get_rect(center=(199 + i * 45, y + 19)))
        if state:
            screen.blit(small.render(state['message'], True, (220, 220, 220)), (180, 445))
        for button in buttons.values():
            button.draw(screen, small, pygame.mouse.get_pos())
        pygame.display.flip()
