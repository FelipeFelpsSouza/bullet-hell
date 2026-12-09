import math

from ... import patterns
from ...config import WIDTH
from .base import Boss


class ArmoredColossus(Boss):
    """Fase 4: casco hexagonal blindado; feixes com aviso, paredes com abertura e canhoes."""
    NAME, RADIUS, RATE = "Colosso Blindado", 48, 1.7
    COLOR, COLOR2 = (143, 163, 184), (255, 102, 68)
    ATTACKS = ["beam", "wall", "cannons", "beam"]

    def move(self, dt, game):
        self.x = WIDTH / 2 + math.sin(self.move_timer * 0.35) * WIDTH * 0.3
        self.y = 105

    def atk_cannons(self, game):
        for side in (-1, 1):
            patterns.aimed(game.enemy_bullets, self.x + side * self.radius * 1.05, self.y + 10, self.n(3, game), 0.18,
                           3.4 * game.d["bullet"], self.COLOR2, game.player, game.elapsed)

    @staticmethod
    def _hexagon(rx, ry):
        return [(math.cos(math.pi / 6 + i * math.pi / 3) * rx, math.sin(math.pi / 6 + i * math.pi / 3) * ry) for i in range(6)]

    def draw_body(self, p, t, angle, main):
        r = self.radius
        steel = (85, 102, 119)
        p.rect(steel, -r * 1.25, -r * 0.2, r * 0.35, r * 0.95)
        p.rect(steel, r * 0.9, -r * 0.2, r * 0.35, r * 0.95)
        p.polygon(main, self._hexagon(r, r * 0.9))
        p.polygon((58, 71, 86), self._hexagon(r * 0.62, r * 0.56))
        p.line((42, 51, 64), (-r * 0.8, 0), (r * 0.8, 0), 3)
        p.line((42, 51, 64), (0, -r * 0.8), (0, r * 0.8), 3)
        lit = self.enraged or math.sin(t * 6) > 0
        p.circle(self.COLOR2 if lit else (170, 51, 34), 0, 0, r * 0.2)
        p.circle(self.COLOR2, -r * 1.07, r * 0.75, 5)
        p.circle(self.COLOR2, r * 1.07, r * 0.75, 5)
