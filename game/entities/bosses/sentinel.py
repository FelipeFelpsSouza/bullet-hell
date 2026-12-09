import math

from ...config import WIDTH
from .base import Boss


class Sentinel(Boss):
    """Fase 1: losango com um olho que acompanha o jogador."""
    NAME, RADIUS, RATE = "Sentinela", 34, 1.3
    COLOR, COLOR2 = (68, 221, 255), (255, 255, 255)
    ATTACKS = ["ring", "aimed", "fan"]

    def move(self, dt, game):
        self.x = WIDTH / 2 + math.sin(self.move_timer * 0.6) * WIDTH * 0.28
        self.y = 110

    def draw_body(self, p, t, angle, main):
        r, q = self.radius, self.radius * 0.78
        p.polygon(main, [(-q, -q), (q, -q), (q, q), (-q, q)], math.pi / 4 + math.sin(t) * 0.1)
        p.ellipse((255, 255, 255), 0, 0, r * 1.24, r * 0.72)
        ix, iy = math.cos(angle) * r * 0.2, math.sin(angle) * r * 0.1
        p.circle((255, 34, 68) if self.enraged else (0, 68, 85), ix, iy, r * 0.2)
        p.circle((0, 0, 0), ix, iy, r * 0.08)
