import random
import pygame

from sorting.bubble_sort import bubble_sort
from sorting.comb_sort import comb_sort
from sorting.quick_sort import quick_sort
from sorting.insertion_sort import insertion_sort
from sorting.odd_even_sort import odd_even_sort
from sorting.cocktail_sort import cocktail_sort
from sorting.gnome_sort import gnome_sort
from sorting.selection_sort import selection_sort
from sorting.shell_sort import shell_sort
from sorting.pancake_sort import pancake_sort
from sorting.heap_sort import heap_sort
from sorting.counting_sort import counting_sort
from sorting.merge_sort import merge_sort
from sorting.radix_sort import radix_sort
from sorting.bucket_sort import bucket_sort
from sorting.three_way_quick_sort import three_way_quick_sort
from sorting.tim_sort import tim_sort
from sorting.bitonic_sort import bitonic_sort
from sorting.cycle_sort import cycle_sort
from sorting.bogo_sort import bogo_sort
from sorting.stalin_sort import stalin_sort
from sorting.bead_sort import bead_sort
from sorting.run_aware_sort import run_aware_sort
from sorting.bogobogo_sort import bogobogo_sort
from sorting.adaptive_sort import adaptive_sort
from sorting.parallel_sort import parallel_sort
from modes.sorting_playback import SortingPlayback
from visualizer import draw_bars, draw_panel
from ui import Button

ALGO_MAP = {
    "Bubble Sort": bubble_sort,
    "Comb Sort": comb_sort,
    "Quick Sort": quick_sort,
    "Insertion Sort": insertion_sort,
    "Selection Sort": selection_sort,
    "Gnome Sort": gnome_sort,
    "Cocktail Sort": cocktail_sort,
    "Odd Even Sort": odd_even_sort,
    "Shell Sort": shell_sort,
    "Pancake Sort": pancake_sort,
    "Heap Sort": heap_sort,
    "Counting Sort": counting_sort,
    "Merge Sort": merge_sort,
    "Radix Sort": radix_sort,
    "Bucket Sort": bucket_sort,
    "3-Way Quick Sort": three_way_quick_sort,
    "Tim Sort (simple)": tim_sort,
    "Bitonic Sort": bitonic_sort,
    "Cycle Sort": cycle_sort,
    "Bogo Sort": bogo_sort,
    "Stalin Sort": stalin_sort,
    "Bead Sort": bead_sort,
    "Natural Merge Sort": run_aware_sort,
    "BogoBogo Sort": bogobogo_sort,
    "Hibrido adaptativo": adaptive_sort,
    "Ordenacion paralela": parallel_sort,
}


def run_sorting_visualization(screen, mode, left_algo, right_algo=None):
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("consolas", 20)
    small = pygame.font.SysFont("consolas", 16)
    names = [left_algo] + ([right_algo] if mode == "COMPARE" else [])
    # Bitonic Sort requires a power-of-two input size.
    size = 4 if any(name in ('Bogo Sort', 'BogoBogo Sort') for name in names) else 32 if 'Bitonic Sort' in names else 40
    base = [random.randint(10, 100) for _ in range(size)]
    playback = SortingPlayback(base, *(ALGO_MAP[name] for name in names))
    btn_prev = Button((150, 540, 145, 40), "<- Paso")
    btn_play = Button((325, 540, 150, 40), "Reproducir")
    btn_next = Button((505, 540, 145, 40), "Paso ->")
    btn_back = Button((20, 20, 120, 40), "Volver")
    playing = False
    last_tick = 0

    while True:
        clock.tick(60)
        mouse = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
            if event.type == pygame.MOUSEBUTTONDOWN:
                if btn_back.clicked(event.pos):
                    return
                if btn_prev.clicked(event.pos):
                    playing = False
                    playback.previous()
                if btn_next.clicked(event.pos):
                    playing = False
                    playback.next()
                if btn_play.clicked(event.pos):
                    playing = not playing
        now = pygame.time.get_ticks()
        if playing and now - last_tick >= 100:
            playback.next()
            last_tick = now
            if all(playback.current[2]) and playback.index == len(playback.history) - 1:
                playing = False

        arrays, events, finished = playback.current
        screen.fill((20, 20, 20))
        for i, name in enumerate(names):
            offset = i * 400
            draw_panel(screen, offset, name, font)
            action = events[i]
            highlight = None if action is None else {
                "indices": (action[1], action[2]),
                "color": {"compare": (255, 90, 90), "pivot": (255, 90, 90), "held_compare": (255, 90, 90), "remove": (255, 140, 50), "bead": (240, 190, 80), "swap": (90, 255, 140),
                          "write": (90, 180, 255), "count": (240, 190, 80),
                          "bucket": (240, 190, 80)}.get(action[0], (255, 255, 255)),
            }
            draw_bars(screen, arrays[i], offset, 400, highlight)

        pygame.draw.rect(screen, (25, 25, 25), (0, 380, 800, 140))
        for i, name in enumerate(names):
            action = events[i]
            description = "Limite de intentos alcanzado" if finished[i] and action and action[0] == "limit" else "Terminado" if finished[i] else (
                "Compara posiciones %s y %s" % (action[1], action[2]) if action and action[0] == "compare" else
                "Intercambia posiciones %s y %s" % (action[1], action[2]) if action and action[0] == "swap" else
                "Escribe en posicion %s" % action[1] if action and action[0] == "write" else
                "Cuenta el valor en posicion %s" % action[1] if action and action[0] == "count" else
                "Distribuye valor de posicion %s" % action[1] if action and action[0] == "bucket" else
                "Compara posicion %s con pivote" % action[1] if action and action[0] == "pivot" else
                "Compara posicion %s con valor guardado" % action[1] if action and action[0] == "held_compare" else
                "Descarta un valor fuera de orden" if action and action[0] == "remove" else
                "Distribuye cuentas de la posicion %s" % action[1] if action and action[0] == "bead" else
                "Estrategia elegida: " + action[0][9:] if action and action[0].startswith("strategy_") else
                "Limite de intentos alcanzado" if action and action[0] == "limit" else "Preparado"
            )
            screen.blit(small.render(name + ": " + description, True, (220, 220, 220)), (20, 390 + 24 * i))
        screen.blit(small.render("Paso %d | Rojo: compara  Verde: intercambia  Azul: escribe" % playback.index, True, (190, 190, 190)), (20, 460))
        pygame.draw.rect(screen, (30, 30, 30), (0, 520, 800, 80))
        btn_play.text = "Pausar" if playing else "Reproducir"
        for button in (btn_prev, btn_play, btn_next, btn_back):
            button.draw(screen, font, mouse)
        pygame.display.flip()
