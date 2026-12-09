import math
import random

from ... import patterns
from ...config import WIDTH
from .base import Boss


class VoidHerald(Boss):
    """Fase 5: asas e olho vertical; some, reaparece em outro lugar e solta orbes perseguidores."""
    NAME, RADIUS, RATE = "Arauto do Vácuo", 50, 1.3
    COLOR, COLOR2 = (153, 102, 255), (224, 204, 255)
    ATTACKS = ["blink", "homing", "fan", "blink", "homing"]
    FADE = 0.3

    def __init__(self, hp, d):
        super().__init__(hp, d)
        self.blink = None        # None ou [fase (0=some, 1=volta), tempo]
        self.target_x = WIDTH / 2

    def can_attack(self):
        return self.blink is None

    def atk_blink(self, game):
        self.blink = [0, 0.0]

    def move(self, dt, game):
        if self.blink:
            self._update_blink(dt, game)
            return
        t = self.move_timer
        self.target_x = WIDTH / 2 + math.sin(t * 0.4) * WIDTH * 0.22
        self.x += (self.target_x - self.x) * min(1.0, dt * 1.5)
        self.y = 110 + math.sin(t * 0.9) * 15

    def _update_blink(self, dt, game):
        phase, _ = self.blink
        self.blink[1] += dt
        if phase == 0:
            self.alpha = max(0.0, 1 - self.blink[1] / self.FADE)
            if self.blink[1] >= self.FADE:
                self.blink = [1, 0.0]
                self.target_x = self.x = WIDTH * (0.15 + random.random() * 0.7)
        else:
            self.alpha = min(1.0, self.blink[1] / self.FADE)
            if self.blink[1] >= self.FADE:
                self.alpha, self.blink = 1.0, None
                d = game.d
                patterns.ring(game.enemy_bullets, self.x, self.y, round((20 if self.enraged else 14) * d["count"]), 2.2 * d["bullet"], self.COLOR, game.elapsed)
                patterns.aimed(game.enemy_bullets, self.x, self.y, 3, 0.2, 3.6 * d["bullet"], self.COLOR2, game.player, game.elapsed)

    def draw_body(self, p, t, angle, main):
        r = self.radius
        flap = math.sin(t * 4) * 0.25
        wing = [(r * 0.3, -r * 0.3), (r * 1.5, -r * 0.9 + flap * 20), (r * 1.1, r * 0.1), (r * 1.35, r * 0.7), (r * 0.3, r * 0.4)]
        for side in (-1, 1):
            p.polygon(main, [(side * x, y) for x, y in wing], side * flap)
        p.circle((42, 26, 85), 0, 0, r * 0.62)
        p.circle(main, 0, 0, r * 0.56)
        p.circle((26, 15, 51), 0, r * 0.05, r * 0.5)
        p.ellipse((255, 34, 68) if self.enraged else self.COLOR2, math.cos(angle) * 4, math.sin(angle) * 3, r * 0.16, r * 0.6)
