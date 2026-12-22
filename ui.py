import pygame

BG_DARK = (20, 20, 20)
PANEL = (30, 30, 30)
BORDER = (90, 90, 90)
BTN = (70, 70, 70)
BTN_HOVER = (100, 100, 100)

class Button:
    def __init__(self, rect, text):
        self.rect = pygame.Rect(rect)
        self.text = text

    def draw(self, screen, font, mouse):
        color = BTN_HOVER if self.rect.collidepoint(mouse) else BTN
        pygame.draw.rect(screen, color, self.rect, border_radius=8)
        pygame.draw.rect(screen, BORDER, self.rect, 2, border_radius=8)
        label = font.render(self.text, True, (255, 255, 255))
        available = max(1, self.rect.width - 12)
        if label.get_width() > available:
            height = max(1, round(label.get_height() * available / label.get_width()))
            label = pygame.transform.smoothscale(label, (available, height))
        screen.blit(label, label.get_rect(center=self.rect.center))

    def clicked(self, pos):
        return self.rect.collidepoint(pos)


def choose_from_list(screen, names, selected):
    clock = pygame.time.Clock()
    font = pygame.font.SysFont('consolas', 17)
    page_size = 16
    page = selected // page_size
    pages = max(1, (len(names) + page_size - 1) // page_size)
    previous = Button((100, 520, 180, 40), 'Pagina anterior')
    following = Button((520, 520, 180, 40), 'Pagina siguiente')
    cancel = Button((320, 520, 160, 40), 'Cancelar')
    while True:
        clock.tick(60)
        choices = []
        for offset, name in enumerate(names[page * page_size:(page + 1) * page_size]):
            column, row = divmod(offset, 8)
            choices.append((page * page_size + offset, Button((80 + column * 330, 105 + row * 48, 310, 40), name)))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return selected
                if event.key in (pygame.K_LEFT, pygame.K_PAGEUP):
                    page = (page - 1) % pages
                if event.key in (pygame.K_RIGHT, pygame.K_PAGEDOWN):
                    page = (page + 1) % pages
            if event.type == pygame.MOUSEBUTTONDOWN:
                if cancel.clicked(event.pos):
                    return selected
                if previous.clicked(event.pos):
                    page = (page - 1) % pages
                elif following.clicked(event.pos):
                    page = (page + 1) % pages
                else:
                    for index, button in choices:
                        if button.clicked(event.pos):
                            return index
        screen.fill((20, 20, 20))
        screen.blit(font.render(f'Selecciona una opcion - pagina {page + 1}/{pages}', True, (255, 255, 255)), (80, 35))
        mouse = pygame.mouse.get_pos()
        for _, button in choices:
            button.draw(screen, font, mouse)
        for button in (previous, following, cancel):
            button.draw(screen, font, mouse)
        pygame.display.flip()
