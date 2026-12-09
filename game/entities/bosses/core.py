import math

from ... import patterns
from ...config import WIDTH
from .base import Boss


class CollapsingCore(Boss):
    """Fase 3: nucleo pulsante com 4 satelites que atiram na direcao do jogador."""
    NAME, RADIUS, RATE = "Núcleo Colapsante", 44, 1.2
    COLOR, COLOR2 = (255, 153, 51), (255, 238, 136)
    ATTACKS = ["satellites", "rain", "ring", "satellites"]

    def move(self, dt, game):
        t = self.move_timer
        self.x = WIDTH / 2 + math.cos(t * 0.7) * WIDTH * 0.25
        self.y = 125 + math.sin(t * 0.7) * 45

    def satellite_positions(self):
        out = []
        for k in range(4):
            a = self.move_timer * 1.6 + k * math.pi / 2
            out.append((self.x + math.cos(a) * self.radius * 1.5, self.y + math.sin(a) * self.radius * 1.5))
        return out

    def atk_satellites(self, game):
        for sx, sy in self.satellite_positions():
            patterns.aimed(game.enemy_bullets, sx, sy, 3 if self.enraged else 1, 0.2, 3.4 * game.d["bullet"], (255, 170, 51), game.player, game.elapsed)

    def draw_body(self, p, t, angle, main):
        r = self.radius
        p.circle(main, 0, 0, r * (0.72 + math.sin(t * 5) * 0.06))
        p.circle(self.COLOR2, 0, 0, r * (0.36 + math.sin(t * 5 + 1) * 0.05))
        for k in range(4):
            a = t * 1.6 + k * math.pi / 2
            sx, sy = math.cos(a) * r * 1.5, math.sin(a) * r * 1.5
            p.line((255, 200, 120, 140), (0, 0), (sx, sy), 2)
            p.circle(self.COLOR2, sx, sy, 8)
