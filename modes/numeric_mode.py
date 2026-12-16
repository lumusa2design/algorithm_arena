import pygame
from ui import Button, choose_from_list
from numeric.fibonacci import fibonacci
from numeric.max_number import max_number
from numeric.min_number import min_number
from numeric.mean import mean
from numeric.friendly_numbers import friendly_numbers
from numeric.monte_carlo import monte_carlo
from numeric.knapsack import knapsack
from numeric.fractional_knapsack import fractional_knapsack
from numeric.modular_exponentiation import modular_exponentiation
from numeric.greedy_change import greedy_change
from numeric.simulated_annealing import simulated_annealing
from numeric.gauss_jordan import gauss_jordan
from numeric.cholesky import cholesky
from numeric.conjugate_gradient import conjugate_gradient
from numeric.taylor import taylor
from numeric.fourier import fourier
from numeric.kmeans import kmeans
from numeric.bresenham import bresenham
from numeric.dda import dda
from numeric.nsga2_selection import nsga2_selection
from numeric.missing_number import missing_number
from numeric.unbounded_knapsack import unbounded_knapsack
from numeric.gale_shapley import gale_shapley
from numeric.nash import nash
from numeric.kalman_1d import kalman_1d
from numeric.kalman_velocity import kalman_velocity
from numeric.linear_svm import linear_svm
from numeric.nsga2_evolution import nsga2_evolution
from numeric.limited_change import limited_change
from numeric.logic_and import logic_and
from numeric.logic_or import logic_or
from numeric.logic_not import logic_not
from numeric.count_ways import count_ways
from numeric.power import power
from numeric.sieve import sieve
from numeric.binary_conversion import binary_conversion
from numeric.euclid import euclid
from numeric.factorial import factorial
from numeric.tribonacci import tribonacci
from numeric.lucas import lucas

ALGORITHMS = {'Puerta NOT': logic_not, 'Puerta OR': logic_or, 'Puerta AND': logic_and, 'Cambio con limites': limited_change, 'NSGA-II evolutivo': nsga2_evolution, 'SVM lineal': linear_svm, 'Kalman velocidad': kalman_velocity, 'Kalman 1D': kalman_1d, 'Equilibrio de Nash': nash, 'Gale-Shapley': gale_shapley, 'Mochila con repeticion': unbounded_knapsack, 'Numero ausente': missing_number, 'NSGA-II seleccion': nsga2_selection, 'DDA': dda, 'Bresenham': bresenham, 'K-means': kmeans, 'Serie de Fourier': fourier, 'Taylor (exponencial)': taylor, 'Gradiente conjugado': conjugate_gradient, 'Cholesky': cholesky, 'Gauss-Jordan': gauss_jordan, 'Recocido simulado': simulated_annealing, 'Cambio voraz': greedy_change, 'Exponenciacion modular': modular_exponentiation, 'Mochila fraccionaria': fractional_knapsack, 'Mochila 0/1': knapsack, 'Monte Carlo (pi)': monte_carlo, 'Numeros amigos': friendly_numbers, 'Media de lista': mean, 'Minimo de lista': min_number, 'Maximo de lista': max_number, 'Formas de subir escalones': count_ways, 'Potencia rapida': power, 'Criba de Eratostenes': sieve, 'Conversion binaria': binary_conversion, 'Euclides (MCD)': euclid, 'Factorial': factorial, 'Tribonacci': tribonacci, 'Lucas': lucas, 'Fibonacci': fibonacci}


def run_numeric_mode(screen):
    clock = pygame.time.Clock()
    font = pygame.font.SysFont('consolas', 19)
    small = pygame.font.SysFont('consolas', 15)
    names = list(ALGORITHMS)
    index = 0
    numbers, active = ['10', '4', '3'], 0
    steps, position = [], -1
    fields = [pygame.Rect(130, 155, 130, 40), pygame.Rect(330, 155, 130, 40), pygame.Rect(530, 155, 130, 40)]
    buttons = {'back': Button((20, 20, 120, 40), 'Volver'),
               'kind': Button((200, 80, 250, 40), names[0]),
               'run': Button((500, 80, 150, 40), 'Calcular'),
               'prev': Button((200, 520, 160, 40), '<- Paso'),
               'next': Button((440, 520, 160, 40), 'Paso ->')}
    while True:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_PAGEUP, pygame.K_PAGEDOWN):
                    index = (index + (-1 if event.key == pygame.K_PAGEUP else 1)) % len(names)
                    buttons['kind'].text = names[index]
                    steps, position = [], -1
                    continue
                if event.key == pygame.K_BACKSPACE:
                    numbers[active] = numbers[active][:-1]
                elif event.unicode.isdigit() and len(numbers[active]) < 3:
                    numbers[active] += event.unicode
                steps, position = [], -1
            if event.type == pygame.MOUSEBUTTONDOWN:
                for i, rect in enumerate(fields):
                    if rect.collidepoint(event.pos):
                        active = i
                if buttons['back'].clicked(event.pos):
                    return
                if buttons['kind'].clicked(event.pos):
                    index = choose_from_list(screen, names, index)
                    buttons['kind'].text = names[index]
                    steps, position = [], -1
                if buttons['run'].clicked(event.pos) and all(numbers):
                    limit = 999 if names[index] in ('Numeros amigos', 'Monte Carlo (pi)', 'Cambio voraz', 'Cambio con limites') else 40
                    n, other, modulus = (min(limit, int(value)) for value in numbers)
                    numbers = [str(n), str(other), str(modulus)]
                    arguments = (n, other, modulus) if names[index] in ('Exponenciacion modular', 'K-means', 'NSGA-II seleccion', 'NSGA-II evolutivo', 'SVM lineal') else (n, other)
                    steps = list(ALGORITHMS[names[index]](*arguments))
                    position = 0
                if buttons['prev'].clicked(event.pos) and position > 0:
                    position -= 1
                if buttons['next'].clicked(event.pos) and position + 1 < len(steps):
                    position += 1
        screen.fill((20, 20, 20))
        screen.blit(font.render('Algoritmos numericos', True, (255, 255, 255)), (260, 25))
        screen.blit(small.render('Re Pag / Av Pag: cambiar algoritmo', True, (180, 180, 180)), (470, 135))
        for i, rect in enumerate(fields):
            pygame.draw.rect(screen, (90, 150, 200) if active == i else (80, 80, 80), rect, 2)
            screen.blit(font.render(('n = ', 'm = ', 'p = ')[i] + numbers[i], True, (255, 255, 255)), (rect.x + 6, rect.y + 8))
        if position >= 0:
            state = steps[position]
            if 'points' in state:
                pygame.draw.rect(screen, (80, 80, 80), (260, 230, 210, 210), 1)
                pygame.draw.arc(screen, (150, 150, 150), (50, 230, 420, 420), 0, 1.57079632679, 1)
                for px, py, hit in state['points']:
                    pygame.draw.circle(screen, (80, 220, 130) if hit else (230, 100, 90),
                                       (int(260 + px * 210), int(440 - py * 210)), 2)
            if 'scatter' in state:
                colors = [(240, 100, 100), (100, 200, 240), (120, 230, 130), (240, 200, 90), (200, 130, 230)]
                pygame.draw.rect(screen, (80, 80, 80), (260, 230, 210, 210), 1)
                for px, py, group in state['scatter']:
                    pygame.draw.circle(screen, colors[group % len(colors)], (int(260 + px * 210), int(440 - py * 210)), 4)
                for group, (px, py) in enumerate(state.get('centers', [])):
                    pygame.draw.circle(screen, colors[group % len(colors)], (int(260 + px * 210), int(440 - py * 210)), 8, 2)
                if 'decision' in state:
                    wx, wy, bias = state['decision']
                    if abs(wy) > 1e-8:
                        y0, y1 = -bias / wy, -(wx + bias) / wy
                        if max(abs(y0), abs(y1)) < 100:
                            original_clip = screen.get_clip()
                            screen.set_clip(pygame.Rect(260, 230, 210, 210))
                            pygame.draw.line(screen, (240, 240, 240), (260, int(440 - y0 * 210)), (470, int(440 - y1 * 210)), 2)
                            screen.set_clip(original_clip)
            if 'grid' in state:
                x_end, y_end = state['endpoint']
                pixel_size = max(4, min(30, 200 // (max(abs(x_end), abs(y_end)) + 1)))
                for x, y in state['grid']:
                    pygame.draw.rect(screen, (90, 210, 150), (270 + x * pixel_size, 240 + y * pixel_size, pixel_size - 1, pixel_size - 1))
            for i, value in enumerate(state.get('values', [])[-24:]):
                matrix_mode = names[index] in ('Gauss-Jordan', 'Cholesky')
                x, y = (130, 245 + i * 43) if matrix_mode else (35 + (i % 6) * 125, 245 + (i // 6) * 43)
                if names[index] == 'Equilibrio de Nash':
                    x, y = 260 + (i % 2) * 125, 265 + (i // 2) * 55
                label = str(value)
                original_index = max(0, len(state.get('values', [])) - 24) + i
                color = (220, 100, 70) if state.get('focus') == original_index else (60, 105, 145)
                pygame.draw.rect(screen, color, (x, y, 540 if matrix_mode else 110, 34), border_radius=4)
                screen.blit(small.render(label[:60] if matrix_mode else label[:12], True, (255, 255, 255)), (x + 5, y + 8))
            screen.blit(small.render(state.get('message', '')[:90], True, (230, 230, 230)), (35, 450))
            if names[index] in ('Maximo de lista', 'Minimo de lista', 'Media de lista'):
                screen.blit(small.render('n: elementos | m: semilla de la lista', True, (190, 190, 190)), (35, 220))
            if names[index] in ('Mochila 0/1', 'Mochila fraccionaria', 'Mochila con repeticion'):
                screen.blit(small.render('n: capacidad | m: semilla | objetos: peso/valor', True, (190, 190, 190)), (35, 220))
            if names[index] == 'Cambio voraz':
                screen.blit(small.render('n: importe en centimos', True, (190, 190, 190)), (35, 220))
            if names[index] == 'Cambio con limites':
                screen.blit(small.render('n: centimos | m: existencias de cada denominacion', True, (190, 190, 190)), (35, 220))
            if names[index] == 'Recocido simulado':
                screen.blit(small.render('n: iteraciones | m: semilla | minimizar (x-7)^2', True, (190, 190, 190)), (35, 220))
            if names[index] in ('Cholesky', 'Gauss-Jordan', 'Gradiente conjugado'):
                screen.blit(small.render('Ejemplo de matriz fijo: no utiliza n, m ni p', True, (190, 190, 190)), (35, 220))
            if names[index] == 'Gale-Shapley':
                screen.blit(small.render('Ejemplo fijo: 3 proponentes y 3 receptores', True, (190, 190, 190)), (35, 220))
            if names[index] == 'Equilibrio de Nash':
                screen.blit(small.render('Juego 2x2: m par dilema; m impar coordinacion', True, (190, 190, 190)), (35, 220))
            if names[index] == 'Taylor (exponencial)':
                screen.blit(small.render('n: numero de terminos | m: valor de x', True, (190, 190, 190)), (35, 220))
            if names[index] == 'Serie de Fourier':
                screen.blit(small.render('Onda cuadrada: n terminos, m grados', True, (190, 190, 190)), (35, 220))
            if names[index] == 'K-means':
                screen.blit(small.render('n: puntos | m: semilla | p: grupos', True, (190, 190, 190)), (35, 220))
            if names[index] == 'NSGA-II seleccion':
                screen.blit(small.render('n: puntos | m: semilla | p: seleccionados; minimiza ambos objetivos', True, (190, 190, 190)), (35, 220))
            if names[index] == 'NSGA-II evolutivo':
                screen.blit(small.render('n: generaciones | m: semilla | p: poblacion', True, (190, 190, 190)), (35, 220))
            if names[index] in ('Bresenham', 'DDA'):
                screen.blit(small.render('Dibuja desde (0,0) hasta (n,m)', True, (190, 190, 190)), (35, 220))
            if names[index] == 'Numero ausente':
                screen.blit(small.render('Lista 0..n; se omite m (limitado a n)', True, (190, 190, 190)), (35, 220))
            if names[index] == 'Kalman 1D':
                screen.blit(small.render('n: medidas | m: semilla | estado real fijo: 10', True, (190, 190, 190)), (35, 220))
            if names[index] == 'Kalman velocidad':
                screen.blit(small.render('n: medidas | m: semilla | velocidad real: 1', True, (190, 190, 190)), (35, 220))
            if names[index] in ('Puerta AND', 'Puerta OR', 'Puerta NOT'):
                screen.blit(small.render('n y m: entradas; 0 es falso, otro valor es verdadero', True, (190, 190, 190)), (35, 220))
            if names[index] == 'SVM lineal':
                screen.blit(small.render('n: muestras | m: semilla | p: epocas', True, (190, 190, 190)), (35, 220))
            screen.blit(small.render(f'Paso {position + 1} de {len(steps)}', True, (200, 200, 200)), (35, 478))
        for button in buttons.values():
            button.draw(screen, small, pygame.mouse.get_pos())
        pygame.display.flip()
