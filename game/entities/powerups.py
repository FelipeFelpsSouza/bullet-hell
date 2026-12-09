"""Itens que caem dos inimigos."""
import pygame

from ..assets import font_small
from ..config import POWERUP_COLORS, POWERUP_LETTERS
from .base import FAR, Entity


class PowerUp(Entity):
    BOUNDS = (FAR, FAR, FAR, 30)

    def __init__(self, x, y, kind):
        super().__init__(x, y, 10)
        self.vy = 1.4
        self.kind = kind

    def update(self, dt, game=None):
        self.y += self.vy * dt * 60

    def draw(self, surface):
        pygame.draw.circle(surface, POWERUP_COLORS[self.kind], (int(self.x), int(self.y)), self.radius)
        letter = font_small.render(POWERUP_LETTERS[self.kind], True, (10, 10, 10))
        surface.blit(letter, letter.get_rect(center=(int(self.x), int(self.y))))
