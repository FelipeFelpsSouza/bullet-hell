"""Inimigos comuns: Enemy (base) -> Descender (Drifter, Shooter), Diver, Kamikaze."""
import math
import random

import pygame

from .. import patterns
from ..config import WIDTH
from .base import Entity


class Enemy(Entity):
    BOUNDS = (60, 60, 120, 40)
    POINTS = 0
    RADIUS = 10
    COLOR = (255, 255, 255)
    DIES_ON_CONTACT = False

    def __init__(self, hp, d):
        super().__init__(0, 0, self.RADIUS)
        self.hp = self.max_hp = max(1, round(hp * d["hp"]))
        self.color = self.COLOR
        self.points = self.POINTS
        self.fire_timer = random.uniform(0, 1)
        self.fire_interval = 999

    def take_hit(self, damage=1):
        """Retorna True se morreu."""
        self.hp -= damage
        return self.hp <= 0

    def update(self, dt, game):
        self.fire_timer += dt

    def try_fire(self, game):
        if self.fire_timer > self.fire_interval:
            self.fire_timer = 0
            self.shoot(game)

    def shoot(self, game):
        pass

    def draw(self, surface):
        self.draw_body(surface)
        if self.max_hp > 1:
            w = self.radius * 2
            bx, by = self.x - w / 2, self.y - self.radius - 8
            pygame.draw.rect(surface, (60, 60, 70), (bx, by, w, 3))
            pygame.draw.rect(surface, (120, 255, 120), (bx, by, w * max(self.hp, 0) / self.max_hp, 3))

    def draw_body(self, surface):
        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.radius)


class Descender(Enemy):
    """Entra por cima, desce ate `target_y` e fica parado atirando."""
    VY = 1.0
    TARGET_Y = (90, 210)
    X_MARGIN = 40
    FIRE = (1.4, 2.0)

    def __init__(self, hp, d):
        super().__init__(hp, d)
        self.x = random.uniform(self.X_MARGIN, WIDTH - self.X_MARGIN)
        self.y = -30
        self.target_y = random.uniform(*self.TARGET_Y)
        self.fire_interval = random.uniform(*self.FIRE) / d["fire"]

    def update(self, dt, game):
        if self.y < self.target_y:
            self.y += self.VY
        super().update(dt, game)


class Drifter(Descender):
    POINTS, RADIUS, COLOR = 80, 14, (255, 136, 85)
    VY, TARGET_Y, FIRE = 1.6, (90, 210), (1.4, 2.0)

    def shoot(self, game):
        d = game.d
        patterns.aimed(game.enemy_bullets, self.x, self.y, 2 if d["count"] > 1.2 else 1, 0.18,
                       3.2 * d["bullet"], (255, 102, 153), game.player, game.elapsed)


class Shooter(Descender):
    POINTS, RADIUS, COLOR = 100, 16, (204, 102, 255)
    VY, TARGET_Y, FIRE, X_MARGIN = 1.2, (70, 160), (1.6, 2.0), 60

    def shoot(self, game):
        d = game.d
        patterns.ring(game.enemy_bullets, self.x, self.y, round(10 * d["count"]), 1.8 * d["bullet"], (204, 136, 255), game.elapsed)

    def draw_body(self, surface):
        pts = [(self.x + math.cos(i / 6 * math.pi * 2) * self.radius, self.y + math.sin(i / 6 * math.pi * 2) * self.radius) for i in range(6)]
        pygame.draw.polygon(surface, self.color, pts)


class Diver(Enemy):
    """Cruza a tela de lado, ondulando, e atira mirado."""
    POINTS, RADIUS, COLOR = 60, 11, (102, 204, 255)

    def __init__(self, hp, d):
        super().__init__(hp, d)
        from_left = random.random() < 0.5
        self.x = -20 if from_left else WIDTH + 20
        self.y = random.uniform(60, 200)
        self.vx = (1 if from_left else -1) * random.uniform(2.2, 2.8) * (0.85 + 0.15 * d["bullet"])
        self.phase = random.uniform(0, math.pi * 2)
        self.fire_interval = random.uniform(1.0, 1.5) / d["fire"]

    def update(self, dt, game):
        self.x += self.vx
        self.y += math.sin(game.elapsed * 2 + self.phase) * 1.1
        super().update(dt, game)

    def shoot(self, game):
        d = game.d
        patterns.aimed(game.enemy_bullets, self.x, self.y, 2 if d["count"] > 1.2 else 1, 0.18,
                       3.2 * d["bullet"], (255, 102, 153), game.player, game.elapsed)


class Kamikaze(Enemy):
    """Persegue o jogador em tempo real, com limite de curva (da pra desviar)."""
    POINTS, RADIUS, COLOR = 40, 9, (255, 68, 102)
    DIES_ON_CONTACT = True
    HOMING_TIME, WARN_TIME = 3.8, 0.6

    def __init__(self, hp, d):
        super().__init__(hp, d)
        self.x = random.uniform(20, WIDTH - 20)
        self.y = -20
        self.ang = math.pi / 2
        self.speed = (3.2 + random.uniform(0, 0.5)) * d["kami_speed"]
        self.turn = d["kami_turn"]
        self.homing = self.HOMING_TIME
        self.warn = self.WARN_TIME

    def update(self, dt, game):
        self.warn -= dt
        if self.homing > 0:
            self.homing -= dt
            want = math.atan2(game.player.y - self.y, game.player.x - self.x)
            diff = math.atan2(math.sin(want - self.ang), math.cos(want - self.ang))
            step = self.turn * dt
            self.ang += max(-step, min(step, diff))
        spd = self.speed * (0.35 if self.warn > 0 else 1.0) * dt * 60
        self.x += math.cos(self.ang) * spd
        self.y += math.sin(self.ang) * spd

    def draw_body(self, surface):
        col = (255, 255, 255) if self.warn > 0 and int(self.warn * 14) % 2 == 0 else self.color
        r = self.radius
        rot = self.ang + math.pi / 2
        c, s = math.cos(rot), math.sin(rot)
        local = [(0, -r * 1.3), (-r * 0.9, r), (0, r * 0.5), (r * 0.9, r)]
        pygame.draw.polygon(surface, col, [(self.x + px * c - py * s, self.y + px * s + py * c) for px, py in local])


ENEMY_TYPES = {"drifter": Drifter, "diver": Diver, "shooter": Shooter, "kamikaze": Kamikaze}


def create_enemy(kind, hp, d):
    return ENEMY_TYPES[kind](hp, d)
