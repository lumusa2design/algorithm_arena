import pygame
from ui import Button
from maths.root_finding.bisection import Bisection
from maths.root_finding.regula_falsi import RegulaFalsi
from maths.root_finding.newton_raphson import NewtonRaphson
from maths.root_finding.secant import Secant
from maths.root_finding.brent import Brent
from maths.root_finding.muller import Muller
from modes.math_root_finding_visualizer import run_math_root_finding_visualizer


def run_math_root_finding_mode(screen):
    clock = pygame.time.Clock()
    font = pygame.font.SysFont('consolas', 20)
    buttons = [(Button((260, 210, 280, 45), 'Biseccion'), Bisection),
               (Button((260, 275, 280, 45), 'Regla falsa'), RegulaFalsi),
               (Button((260, 340, 280, 45), 'Newton-Raphson'), NewtonRaphson),
               (Button((260, 405, 280, 45), 'Secante'), Secant),
               (Button((260, 460, 280, 40), 'Brent'), Brent),
               (Button((260, 510, 280, 40), 'Muller'), Muller)]
    back = Button((20, 20, 120, 40), 'Volver')
    while True:
        clock.tick(60)
        mouse = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
            if event.type == pygame.MOUSEBUTTONDOWN:
                if back.clicked(event.pos):
                    return
                for button, algorithm in buttons:
                    if button.clicked(event.pos):
                        f = lambda x: x**3 - x - 2
                        run_math_root_finding_visualizer(screen, algorithm(f, a=1, b=2), f, (0, 3))
        screen.fill((20, 20, 20))
        screen.blit(font.render('Busqueda de raices: f(x) = x^3 - x - 2', True, (255, 255, 255)), (120, 130))
        for button, _ in buttons:
            button.draw(screen, font, mouse)
        back.draw(screen, font, mouse)
        pygame.display.flip()
