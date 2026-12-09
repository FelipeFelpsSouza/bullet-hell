"""Boss (base): ciclo de vida, enrage, ataques e desenho comuns.

Para criar um chefe novo: herde de Boss, defina NAME/RADIUS/RATE/COLOR/COLOR2/ATTACKS,
implemente move() e draw_body(), e (se precisar) novos metodos atk_<nome>().
Os ataques em ATTACKS sao procurados como metodos `atk_<nome>` (biblioteca em attacks.py)."""
import math
from abc import ABC, abstractmethod

import pygame

from ...config import WIDTH
from ..base import Entity
from ..effects import Particle
from .attacks import BossAttacks
from .painter import BodyPainter


class Boss(BossAttacks, Entity, ABC):
    NAME = "Chefe"
    RADIUS = 40
    RATE = 1.3                      # segundos entre ataques (dividido pela dificuldade)
    COLOR = (255, 255, 255)
    COLOR2 = (255, 255, 255)
    ATTACKS = ["ring"]
    BOUNDS = (200, 200, 200, 200)

    def __init__(self, hp, d):
        super().__init__(WIDTH / 2, -60, self.RADIUS)
        self.hp = self.max_hp = hp * d["boss_hp"]
        self.attack_index = 0
        self.attack_timer = 0.0
        self.move_timer = 0.0
        self.entering = True
        self.enraged = False
        self.alpha = 1.0
        self.flash = 0.0
        self.effects = []

    # ---------- ciclo de vida ----------
    def take_hit(self, damage=1):
        self.hp -= damage
        return self.hp <= 0

    def update(self, dt, game):
        if self.entering:
            self.y += 1.6
            if self.y >= 110:
                self.y, self.entering = 110, False
            return
        self.move_timer += dt
        self.flash = max(0.0, self.flash - dt)
        if not self.enraged and self.hp <= self.max_hp * 0.5:
            self._enrage(game)
        self.move(dt, game)
        self._run_attacks(dt, game)
        self.effects = [fx for fx in self.effects if fx.update(dt, self, game)]

    def _enrage(self, game):
        self.enraged, self.flash, self.attack_timer = True, 1.0, -0.9
        self.effects = []
        game.enemy_bullets.clear()
        game.particles.extend(Particle.burst(self.x, self.y, 40, (255, 34, 68), speed=(2, 6), life=0.8))

    @abstractmethod
    def move(self, dt, game):
        """Cada chefe define o seu movimento."""

    def can_attack(self):
        return True

    def solid(self):
        """Causa dano por contato (o Arauto invisivel nao causa)."""
        return self.alpha > 0.5

    def _run_attacks(self, dt, game):
        self.attack_timer += dt
        interval = self.RATE / game.d["boss_rate"] * (0.72 if self.enraged else 1.0)
        if self.attack_timer > interval and self.can_attack():
            self.attack_timer = 0
            name = self.ATTACKS[self.attack_index % len(self.ATTACKS)]
            self.attack_index += 1
            getattr(self, "atk_" + name)(game)

    # ---------- desenho ----------
    def draw_body(self, p, t, angle_to_player, main):
        """Subclasses desenham aqui usando o BodyPainter `p` (origem no centro)."""
        p.circle(main, 0, 0, self.radius)

    def draw(self, surface, player=None):
        for fx in self.effects:
            fx.draw(surface)
        r = self.radius
        size = int(r * 5)
        p = BodyPainter(size)
        glow = (255, 34, 68) if self.enraged else self.COLOR
        aura = pygame.Surface((size, size), pygame.SRCALPHA)
        pygame.draw.circle(aura, (*glow, 28), (p.c, p.c), int(r * 1.5))
        p.surf.blit(aura, (0, 0))

        target = (player.x, player.y) if player else (self.x, self.y + 100)
        angle = math.atan2(target[1] - self.y, target[0] - self.x)
        flashing = self.flash > 0 and int(self.flash * 16) % 2 == 0
        self.draw_body(p, self.move_timer, angle, (255, 255, 255) if flashing else self.COLOR)

        if self.alpha < 1.0:
            p.surf.set_alpha(int(self.alpha * 255))
        surface.blit(p.surf, (int(self.x - p.c), int(self.y - p.c)))
