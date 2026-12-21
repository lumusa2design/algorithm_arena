import pygame
from ui import Button, choose_from_list
from text_algorithms.kmp import kmp
from text_algorithms.rabin_karp import rabin_karp
from text_algorithms.boyer_moore import boyer_moore
from text_algorithms.rot13 import rot13
from text_algorithms.caesar import caesar
from text_algorithms.vigenere import vigenere
from text_algorithms.levenshtein import levenshtein
from text_algorithms.anagram import anagram
from text_algorithms.huffman import huffman

ALGORITHMS = {'KMP': kmp, 'Rabin-Karp': rabin_karp, 'Boyer-Moore': boyer_moore, 'ROT13': rot13, 'Cesar': caesar, 'Vigenere': vigenere, 'Levenshtein': levenshtein, 'Anagramas': anagram, 'Huffman': huffman}


def run_text_mode(screen):
    clock = pygame.time.Clock()
    font = pygame.font.SysFont('consolas', 19)
    small = pygame.font.SysFont('consolas', 15)
    names = list(ALGORITHMS)
    selected, active = 0, 'text'
    fields = {'text': 'ABABACABABAC', 'pattern': 'ABABAC'}
    steps, current = [], -1
    buttons = {'back': Button((20, 20, 120, 40), 'Volver'),
               'algorithm': Button((200, 80, 200, 40), names[0]),
               'start': Button((470, 80, 180, 40), 'Buscar'),
               'prev': Button((200, 520, 160, 40), '<- Paso'),
               'next': Button((440, 520, 160, 40), 'Paso ->')}
    text_rect, pattern_rect = pygame.Rect(155, 150, 560, 36), pygame.Rect(155, 200, 560, 36)
    while True:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_PAGEUP, pygame.K_PAGEDOWN):
                    selected = (selected + (-1 if event.key == pygame.K_PAGEUP else 1)) % len(names)
                    buttons['algorithm'].text = names[selected]
                    steps, current = [], -1
                    continue
                if event.key == pygame.K_BACKSPACE:
                    fields[active] = fields[active][:-1]
                elif event.unicode.isprintable() and len(fields[active]) < (32 if active == 'text' else 16):
                    fields[active] += event.unicode
                steps, current = [], -1
            if event.type == pygame.MOUSEBUTTONDOWN:
                if text_rect.collidepoint(event.pos):
                    active = 'text'
                if pattern_rect.collidepoint(event.pos):
                    active = 'pattern'
                if buttons['back'].clicked(event.pos):
                    return
                if buttons['algorithm'].clicked(event.pos):
                    selected = choose_from_list(screen, names, selected)
                    buttons['algorithm'].text = names[selected]
                    steps, current = [], -1
                if buttons['start'].clicked(event.pos):
                    steps = list(ALGORITHMS[names[selected]](fields['text'], fields['pattern']))
                    current = 0
                if buttons['prev'].clicked(event.pos) and current > 0:
                    current -= 1
                if buttons['next'].clicked(event.pos) and current + 1 < len(steps):
                    current += 1
        screen.fill((20, 20, 20))
        screen.blit(font.render('Busqueda de patrones', True, (255, 255, 255)), (275, 25))
        screen.blit(small.render('Re Pag / Av Pag: cambiar algoritmo', True, (180, 180, 180)), (420, 130))
        key_label = 'Clave' if names[selected] in ('Cesar', 'Vigenere') else 'Texto 2' if names[selected] in ('Levenshtein', 'Anagramas') else 'Patron'
        for name, rect, label in [('text', text_rect, 'Texto'), ('pattern', pattern_rect, key_label)]:
            pygame.draw.rect(screen, (80, 120, 160) if active == name else (65, 65, 65), rect, 2)
            screen.blit(font.render(label + ':', True, (220, 220, 220)), (30, rect.y + 7))
            screen.blit(font.render(fields[name], True, (255, 255, 255)), (rect.x + 6, rect.y + 7))
        state = steps[current] if current >= 0 else None
        cell = 21
        for i, char in enumerate(fields['text']):
            color = (220, 100, 70) if state and state['focus'] == i else (70, 90, 110)
            pygame.draw.rect(screen, color, (30 + cell*i, 295, 20, 28))
            screen.blit(small.render(char, True, (255, 255, 255)), (34 + cell*i, 301))
        if state:
            if 'output' in state:
                output = 'Resultado: ' + state['output']
                for row in range(min(3, (len(output) + 69) // 70)):
                    screen.blit(small.render(output[row * 70:(row + 1) * 70], True, (100, 240, 150)), (30, 338 + row * 18))
            else:
                for j, char in enumerate(fields['pattern']):
                    x = 30 + cell * (state['offset'] + j)
                    if 30 <= x <= 730:
                        screen.blit(small.render(char, True, (100, 240, 150)), (x + 4, 338))
            screen.blit(small.render(state['message'][:90], True, (230, 230, 230)), (30, 400))
            if 'output' not in state:
                screen.blit(small.render('Coincidencias: ' + str(state['matches']), True, (230, 230, 230)), (30, 430))
        for button in buttons.values():
            button.draw(screen, small, pygame.mouse.get_pos())
        pygame.display.flip()
