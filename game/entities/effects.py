"""Particulas (explosoes, faiscas)."""
import math
import random

import pygame

from .base import Entity


class Particle(Entity):
    def __init__(self, x, y, vx, vy, color, life=0.6):
        super().__init__(x, y, 3)
        self.vx, self.vy, self.color = vx, vy, color
        self.life = self.max_life = life

    @classmethod
    def burst(cls, x, y, count, color, speed=(1, 4), life=0.6):
        out = []
        for _ in range(count):
            a = random.uniform(0, math.pi * 2)
            s = random.uniform(*speed)
            out.append(cls(x, y, math.cos(a) * s, math.sin(a) * s, color, life))
        return out

    def update(self, dt, game=None):
        self.x += self.vx
        self.y += self.vy
        self.vx *= 0.94
        self.vy *= 0.94
        self.life -= dt

    @property
    def dead(self):
        return self.life <= 0

    def draw(self, surface):
        if self.dead:
            return
        alpha = max(0, min(255, int(255 * (self.life / self.max_life))))
        s = pygame.Surface((6, 6), pygame.SRCALPHA)
        pygame.draw.circle(s, (*self.color, alpha), (3, 3), 3)
        surface.blit(s, (self.x - 3, self.y - 3))
