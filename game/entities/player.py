"""Jogador e arma."""
import math

import pygame

from ..assets import get_ship
from ..config import HEIGHT, HIT_COLOR, MAX_HP, WIDTH
from .base import Entity
from .projectiles import PlayerBullet

# nivel de tiro -> lista de (dx, dy, vx, vy)
SHOT_PATTERNS = [
    [(-8, 0, 0, -9), (8, 0, 0, -9)],
    [(-9, 0, -0.6, -9), (0, -4, 0, -9.2), (9, 0, 0.6, -9)],
    [(-12, 0, -1.4, -8.6), (-6, -2, -0.5, -9), (0, -4, 0, -9.3), (6, -2, 0.5, -9), (12, 0, 1.4, -8.6)],
]


class Player(Entity):
    def __init__(self, hp=MAX_HP):
        super().__init__(WIDTH / 2, HEIGHT * 0.82, 16)
        self.hit_radius = 3
        self.speed = 4.6
        self.focus_speed = 2.1
        self.hp = hp
        self.invuln = 0.0

    def update(self, dt, keys, mouse_pos, control_mode):
        """control_mode: 'keyboard', 'mouse' ou None. Teclado e mouse nunca disputam o
        controle - evita o jogador ser 'puxado' de volta pra posicao antiga do mouse."""
        focus = keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]
        spd = (self.focus_speed if focus else self.speed) * dt * 60

        if control_mode == "keyboard":
            dx = (keys[pygame.K_RIGHT] or keys[pygame.K_d]) - (keys[pygame.K_LEFT] or keys[pygame.K_a])
            dy = (keys[pygame.K_DOWN] or keys[pygame.K_s]) - (keys[pygame.K_UP] or keys[pygame.K_w])
            length = math.hypot(dx, dy)
            if length:
                self.x += dx / length * spd
                self.y += dy / length * spd
        elif control_mode == "mouse":
            mdx, mdy = mouse_pos[0] - self.x, mouse_pos[1] - self.y
            dist = math.hypot(mdx, mdy)
            if dist > spd:
                self.x += mdx / dist * spd
                self.y += mdy / dist * spd
            else:
                self.x, self.y = mouse_pos

        self.x = max(self.radius, min(WIDTH - self.radius, self.x))
        self.y = max(self.radius, min(HEIGHT - self.radius, self.y))
        self.invuln = max(0.0, self.invuln - dt)
        return focus

    def shoot(self, shot_level):
        base_y = self.y - 14
        return [PlayerBullet(self.x + dx, base_y + dy, vx, vy) for dx, dy, vx, vy in SHOT_PATTERNS[shot_level]]

    def draw(self, surface, elapsed, focus, always_show_hitbox, shield_charges, ship_id="plane"):
        pos = (int(self.x), int(self.y))
        if shield_charges > 0:
            pygame.draw.circle(surface, (85, 204, 255), pos, self.radius + 6 + shield_charges, 2)
        if self.invuln > 0 and int(elapsed * 12) % 2 == 0:
            return  # piscando
        ship = get_ship(ship_id)
        if ship:
            surface.blit(ship.surface, (int(self.x - ship.w / 2), int(self.y - ship.h / 2)))
        else:
            pygame.draw.circle(surface, (0, 255, 255), pos, self.radius)
        if focus or always_show_hitbox:
            pygame.draw.circle(surface, HIT_COLOR, pos, self.hit_radius)
