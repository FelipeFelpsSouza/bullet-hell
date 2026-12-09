"""Balas: Bullet (base) -> EnemyBullet / PlayerBullet."""
import math
import random

import pygame

from .base import FAR, Entity


class Bullet(Entity):
    COLOR = (255, 255, 255)

    def __init__(self, x, y, vx, vy, radius, color=None):
        super().__init__(x, y, radius)
        self.vx, self.vy = vx, vy
        self.color = color or self.COLOR

    def update(self, dt, game=None):
        self.x += self.vx * dt * 60
        self.y += self.vy * dt * 60

    def draw(self, surface):
        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.radius)


class EnemyBullet(Bullet):
    """Pode ondular (`wavy`) ou perseguir o jogador por um tempo (`homing`)."""

    def __init__(self, x, y, vx, vy, radius, color, wavy=False, born=0.0, homing=False, hlife=0.0, hturn=0.0):
        super().__init__(x, y, vx, vy, radius, color)
        self.wavy, self.born = wavy, born
        self.homing, self.hlife, self.hturn = homing, hlife, hturn
        self.phase = random.uniform(0, math.pi * 2)

    def update(self, dt, game=None):
        if game is not None:
            if self.wavy:
                self.y += math.sin((game.elapsed - self.born) * 3 + self.phase) * 1.3
            if self.homing and game.elapsed - self.born < self.hlife:
                self._steer(dt, game.player)
        super().update(dt)

    def _steer(self, dt, target):
        speed = math.hypot(self.vx, self.vy)
        cur = math.atan2(self.vy, self.vx)
        diff = math.atan2(target.y - self.y, target.x - self.x) - cur
        diff = math.atan2(math.sin(diff), math.cos(diff))
        step = self.hturn * dt
        new = cur + max(-step, min(step, diff))
        self.vx, self.vy = math.cos(new) * speed, math.sin(new) * speed


class PlayerBullet(Bullet):
    COLOR = (170, 255, 255)
    BOUNDS = (20, 20, 20, FAR)   # so some ao sair por cima/lados

    def __init__(self, x, y, vx=0, vy=-9):
        super().__init__(x, y, vx, vy, 4)
