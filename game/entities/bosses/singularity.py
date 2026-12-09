import math

from ...config import WIDTH
from .base import Boss


class Singularity(Boss):
    """Fase 6 (final): buraco negro com aneis; usa toda a biblioteca de ataques."""
    NAME, RADIUS, RATE = "Singularidade", 56, 1.1
    COLOR, COLOR2 = (255, 255, 255), (255, 68, 136)
    ATTACKS = ["flower", "homing", "wall", "beam", "ring", "rain"]

    def move(self, dt, game):
        t = self.move_timer
        self.x = WIDTH / 2 + math.sin(t * 0.5) * WIDTH * 0.3
        self.y = 120 + math.sin(t * 1.0) * 40      # trajetoria em "8"

    def draw_body(self, p, t, angle, main):
        r = self.radius
        for direction in (1, -1):
            p.ring(self.COLOR2 if direction > 0 else (255, 255, 255), r * 1.35, r * 1.35 * 0.35, -math.degrees(t * 0.8 * direction), 4)
        p.circle((0, 0, 0), 0, 0, r * 0.7)
        edge = (255, 34, 68) if self.enraged else (255, 255, 255)
        p.outline_circle(edge, 0, 0, r * 0.7, 3)
        for i in range(10):
            a = t * 2 + i * math.pi / 5
            rad = r * (0.95 + 0.1 * math.sin(t * 3 + i))
            p.circle((255, 255, 255), math.cos(a) * rad, math.sin(a) * rad, 2.5)
