import time
import pygame
from ui import Button
from modes.sorting_mode import run_sorting_mode
from modes.graph_mode import run_graph_mode
from modes.math_root_finding_mode import run_math_root_finding_mode
from modes.search_mode import run_search_mode
from modes.text_mode import run_text_mode
from modes.structure_mode import run_structure_mode
from modes.numeric_mode import run_numeric_mode
from modes.genetic_mode import run_genetic_mode
from modes.n_queens_mode import run_n_queens_mode


def main():
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Algorithm Arena")
    clock = pygame.time.Clock()

    font = pygame.font.SysFont("consolas", 24)

    STATE_MAIN = "MAIN"
    state = STATE_MAIN

    # ---- Layout ----
    BTN_W = 220
    BTN_X = 400 - BTN_W // 2
    BTN_Y = [110, 152, 194, 236, 278, 320, 362, 404, 446, 488]

    btn_sorting = Button((BTN_X, BTN_Y[0], BTN_W, 50), "Ordenación")
    btn_graphs = Button((BTN_X, BTN_Y[1], BTN_W, 50), "Recorrido de Grafos")
    btn_math_root_finding = Button((BTN_X, BTN_Y[2], BTN_W, 50), "Búsqueda de Raíces")
    btn_search = Button((BTN_X, BTN_Y[3], BTN_W, 50), "Busqueda en listas")
    btn_text = Button((BTN_X, BTN_Y[4], BTN_W, 50), "Busqueda de texto")
    btn_structures = Button((BTN_X, BTN_Y[5], BTN_W, 50), "Estructuras")
    btn_numeric = Button((BTN_X, BTN_Y[6], BTN_W, 45), "Numericos")
    btn_genetic = Button((BTN_X, BTN_Y[7], BTN_W, 40), "Geneticos")
    btn_queens = Button((BTN_X, BTN_Y[8], BTN_W, 40), "N reinas")
    btn_exit = Button((BTN_X, BTN_Y[9], BTN_W, 40), "Salir")
    for button in (btn_sorting, btn_graphs, btn_math_root_finding, btn_search, btn_text, btn_structures, btn_numeric):
        button.rect.height = 40

    # ---- Animación ----
    anim_start = time.time()
    ANIM_DURATION = 0.4

    def ease_out(t):
        return 1 - (1 - t) * (1 - t)

    running = True
    while running:
        clock.tick(60)
        mouse = pygame.mouse.get_pos()
        screen.fill((20, 20, 20))

        elapsed = time.time() - anim_start
        t = min(1.0, elapsed / ANIM_DURATION)
        e = ease_out(t)
        offset_y = int((1 - e) * 80)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                if state == STATE_MAIN:
                    if btn_sorting.clicked(event.pos):
                        run_sorting_mode(screen)
                        anim_start = time.time()
                    if btn_graphs.clicked(event.pos):
                        run_graph_mode(screen)
                        anim_start = time.time()
                    if btn_math_root_finding.clicked(event.pos):
                        run_math_root_finding_mode(screen)
                        anim_start = time.time()
                    if btn_search.clicked(event.pos):
                        run_search_mode(screen)
                        anim_start = time.time()
                    if btn_text.clicked(event.pos):
                        run_text_mode(screen)
                        anim_start = time.time()
                    if btn_structures.clicked(event.pos):
                        run_structure_mode(screen)
                        anim_start = time.time()
                    if btn_numeric.clicked(event.pos):
                        run_numeric_mode(screen)
                        anim_start = time.time()
                    if btn_genetic.clicked(event.pos):
                        run_genetic_mode(screen)
                        anim_start = time.time()
                    if btn_queens.clicked(event.pos):
                        run_n_queens_mode(screen)
                        anim_start = time.time()
                    if btn_exit.clicked(event.pos):
                        running = False

        title = font.render("Algorithm Arena", True, (255, 255, 255))
        title.set_alpha(int(e * 255))
        screen.blit(title, title.get_rect(center=(400, 65)))

        for btn, y in zip(
            [btn_sorting, btn_graphs, btn_math_root_finding, btn_search, btn_text, btn_structures, btn_numeric, btn_genetic, btn_queens, btn_exit],
            BTN_Y
        ):
            btn.rect.y = y + offset_y
            btn.draw(screen, font, mouse)

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
