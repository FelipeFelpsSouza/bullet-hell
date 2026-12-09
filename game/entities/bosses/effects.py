"""Efeitos temporarios gerados pelos chefes (rajadas, paredes, avisos de feixe).
Contrato: update(dt, boss, game) -> True enquanto estiver ativo; draw(surface) opcional."""
import math
import random

import pygame

from ...config import HEIGHT, WIDTH
from ..projectiles import EnemyBullet


class Effect:
    def update(self, dt, boss, game):
        return False

    def draw(self, surface):
        pass


class FlowerStream(Effect):
    """Rajada continua de bracos girando saindo do chefe."""

    def __init__(self, arms, step, speed, color, duration=2.2):
        self.arms, self.step, self.speed, self.color = arms, step, speed, color
        self.time_left, self.acc = duration, 0.0
        self.angle = random.uniform(0, 6.28)

    def update(self, dt, boss, game):
        self.time_left -= dt
        self.acc += dt
        while self.acc >= self.step:
            self.acc -= self.step
            self.angle += 0.28
            for k in range(self.arms):
                a = self.angle + k * math.pi * 2 / self.arms
                game.enemy_bullets.append(EnemyBullet(boss.x, boss.y, math.cos(a) * self.speed, math.sin(a) * self.speed, 4, self.color, born=game.elapsed))
        return self.time_left > 0


class WallStream(Effect):
    """Linha de balas descendo com uma abertura (apos `delay` segundos)."""

    def __init__(self, delay=0.0):
        self.delay = delay

    def update(self, dt, boss, game):
        if self.delay > 0:
            self.delay -= dt
            return True
        gap = game.d["gap"]
        gx = random.uniform(20, WIDTH - gap - 20)
        for x in range(12, WIDTH, 30):
            if not (gx < x < gx + gap):
                game.enemy_bullets.append(EnemyBullet(x, -10, 0, 2.4 * game.d["bullet"], 6, boss.COLOR2, born=game.elapsed))
        return False


class BeamWarning(Effect):
    """Linha vermelha que pisca e depois vira uma coluna rapida de balas."""

    def __init__(self, x, time=0.9):
        self.x, self.time_left = x, time

    def update(self, dt, boss, game):
        self.time_left -= dt
        if self.time_left > 0:
            return True
        for k in range(16):
            game.enemy_bullets.append(EnemyBullet(self.x, -10 - k * 20, 0, 7 * game.d["bullet"], 4, (255, 255, 255), born=game.elapsed))
        return False

    def draw(self, surface):
        a = 0.25 + 0.5 * abs(math.sin(self.time_left * 18))
        line = pygame.Surface((8, HEIGHT), pygame.SRCALPHA)
        pygame.draw.line(line, (255, 80, 80, int(a * 255)), (4, 0), (4, HEIGHT), max(1, int(2 + (0.9 - self.time_left) * 6)))
        surface.blit(line, (int(self.x) - 4, 0))
