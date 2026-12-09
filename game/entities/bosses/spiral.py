import math

from ...config import WIDTH
from .base import Boss


class SpiralGuardian(Boss):
    """Fase 2: tres bracos em espiral girando; solta rajadas em flor."""
    NAME, RADIUS, RATE = "Guardiã Espiral", 38, 1.6
    COLOR, COLOR2 = (255, 85, 221), (255, 187, 238)
    ATTACKS = ["flower", "ring", "aimed", "flower"]

    def move(self, dt, game):
        t = self.move_timer
        self.x = WIDTH / 2 + math.sin(t * 0.5) * WIDTH * 0.3
        self.y = 110 + math.sin(t * 1.1) * 18

    def draw_body(self, p, t, angle, main):
        r = self.radius
        for arm in range(3):
            pts = []
            for i in range(21):
                s = i / 20
                a = t * 1.5 + arm * math.pi * 2 / 3 + s * 2.4
                pts.append((math.cos(a) * s * r * 1.1, math.sin(a) * s * r * 1.1))
            p.polyline(main, pts, 8)
            for x, y in pts[::4]:
                p.circle(main, x, y, 4)
        p.circle(main, 0, 0, r * 0.5)
        p.circle(self.COLOR2, 0, 0, r * 0.3)
        p.circle((255, 34, 68) if self.enraged else (85, 0, 68), math.cos(angle) * r * 0.1, math.sin(angle) * r * 0.1, r * 0.13)
