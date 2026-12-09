"""Menu generico: lista de (rotulo, funcao). Teclado e mouse."""
import pygame

from ..assets import font_big, font_med, font_small
from ..config import ACCENT, BG_COLOR, DIM_TEXT, HEIGHT, TEXT_COLOR, WIDTH


class Menu:
    def __init__(self, title, items, footer=None):
        self.title, self.items, self.footer = title, items, footer
        self.selected = 0

    def handle_key(self, key):
        """Retorna a funcao do item escolhido (ou None)."""
        if key in (pygame.K_UP, pygame.K_w):
            self.selected = (self.selected - 1) % len(self.items)
        elif key in (pygame.K_DOWN, pygame.K_s):
            self.selected = (self.selected + 1) % len(self.items)
        elif key in (pygame.K_RETURN, pygame.K_SPACE):
            return self.items[self.selected][1]
        return None

    def handle_mouse(self, pos, clicked):
        for i, rect in enumerate(self._rects()):
            if rect.collidepoint(pos):
                self.selected = i
                if clicked:
                    return self.items[i][1]
        return None

    def _rects(self):
        start_y = HEIGHT / 2 - len(self.items) * 52 / 2
        rects = []
        for i in range(len(self.items)):
            rect = pygame.Rect(0, 0, 340, 44)
            rect.center = (WIDTH / 2, start_y + i * 52)
            rects.append(rect)
        return rects

    def draw(self, surface):
        surface.fill(BG_COLOR)
        title = font_big.render(self.title, True, ACCENT)
        surface.blit(title, title.get_rect(center=(WIDTH / 2, HEIGHT / 2 - 220)))
        for i, ((label, _), rect) in enumerate(zip(self.items, self._rects())):
            active = i == self.selected
            if active:
                pygame.draw.rect(surface, (0, 60, 60), rect, border_radius=8)
                pygame.draw.rect(surface, ACCENT, rect, 2, border_radius=8)
            text = font_med.render(label, True, ACCENT if active else TEXT_COLOR)
            surface.blit(text, text.get_rect(center=rect.center))
        if self.footer:
            foot = font_small.render(self.footer, True, DIM_TEXT)
            surface.blit(foot, foot.get_rect(center=(WIDTH / 2, HEIGHT - 40)))
