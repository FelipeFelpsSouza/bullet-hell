"""GameSession: uma partida em andamento (entidades, colisoes, power-ups, pontuacao)."""
import random

import pygame

from .config import (BG_COLOR, DIFF, HEIGHT, MAX_FIRE_LEVEL, MAX_HP, MAX_SHIELD, MAX_SHOT_LEVEL,
                     POWERUP_TYPES, WIDTH, BOSS_POINTS)
from .collisions import Collisions
from .entities.effects import Particle
from .entities.player import Player
from .entities.powerups import PowerUp
from .phase_runner import PhaseRunner
from .ui.hud import draw_hud


class GameSession:
    def __init__(self, difficulty="Normal", phase_index=0, score=0.0, hp=MAX_HP,
                 shot_level=0, fire_level=0, shield_charges=0, ship_id="plane"):
        self.player = Player(hp)
        self.ship_id = ship_id
        self.difficulty = difficulty
        self.phase = PhaseRunner(phase_index)
        self.collisions = Collisions(self)

        self.enemy_bullets, self.player_bullets = [], []
        self.enemies, self.particles, self.power_ups = [], [], []

        self.elapsed = 0.0
        self.score = score
        self.alive = True
        self.hit_flash = 0.0
        self.fire_timer = 0.0
        self.shot_level, self.fire_level, self.shield_charges = shot_level, fire_level, shield_charges

    # ---------- construcao / save ----------
    @classmethod
    def restore(cls, data, settings):
        return cls(
            difficulty=data.get("difficulty", settings["difficulty"]),
            phase_index=data.get("phase_index", 0),
            score=data.get("score", 0.0),
            hp=data.get("hp", MAX_HP),
            shot_level=data.get("shot_level", 0),
            fire_level=data.get("fire_level", 0),
            shield_charges=data.get("shield_charges", 0),
            ship_id=settings.get("selected_ship", "plane"),
        )

    def snapshot(self):
        return {"phase_index": self.phase.index, "score": self.score, "hp": self.player.hp,
                "difficulty": self.difficulty, "shot_level": self.shot_level,
                "fire_level": self.fire_level, "shield_charges": self.shield_charges}

    # ---------- atalhos ----------
    @property
    def d(self):
        return DIFF.get(self.difficulty, DIFF["Normal"])

    @property
    def boss(self):
        return self.phase.boss

    def next_phase(self):
        self.phase = PhaseRunner(self.phase.index + 1)
        self.enemy_bullets, self.enemies = [], []

    def fire_cooldown(self):
        return 0.16 * (0.82 ** self.fire_level)

    # ---------- eventos de jogo ----------
    def apply_powerup(self, kind):
        if kind == "spread":
            self.shot_level = min(MAX_SHOT_LEVEL, self.shot_level + 1)
        elif kind == "rapidfire":
            self.fire_level = min(MAX_FIRE_LEVEL, self.fire_level + 1)
        elif kind == "shield":
            self.shield_charges = min(MAX_SHIELD, self.shield_charges + 1)
        elif kind == "life":
            if self.player.hp < MAX_HP:
                self.player.hp += 1
            else:
                self.score += 200

    def maybe_drop_powerup(self, x, y, guaranteed=False):
        if guaranteed or random.random() <= self.d["drop"]:
            self.power_ups.append(PowerUp(x, y, random.choice(POWERUP_TYPES)))

    def on_player_hit(self):
        p = self.player
        if self.shield_charges > 0:
            self.shield_charges -= 1
            p.invuln, self.hit_flash = 0.6, 0.5
            self.particles += Particle.burst(p.x, p.y, 14, (85, 204, 255), speed=(2.4, 2.4), life=0.4)
            return
        p.hp -= 1
        p.invuln, self.hit_flash = 1.6, 1.0
        self.particles += Particle.burst(p.x, p.y, 18, (255, 51, 85))
        if p.hp <= 0:
            self.alive = False

    def kill_enemy(self, en):
        self.score += en.points
        self.particles += Particle.burst(en.x, en.y, 14, en.color, life=0.5)
        self.maybe_drop_powerup(en.x, en.y)

    def kill_boss(self):
        b = self.boss
        self.score += BOSS_POINTS
        self.particles += Particle.burst(b.x, b.y, 50, (255, 170, 85), speed=(1, 6), life=1.0)
        self.maybe_drop_powerup(b.x, b.y, guaranteed=True)
        self.phase.finish_boss()
        self.enemy_bullets = []

    # ---------- atualizacao ----------
    def update(self, dt, keys, mouse_pos, control_mode):
        self.elapsed += dt
        focus = self.player.update(dt, keys, mouse_pos, control_mode)

        self.fire_timer += dt
        if self.fire_timer > self.fire_cooldown():   # tiro automatico, independe do controle
            self.fire_timer = 0
            self.player_bullets += self.player.shoot(self.shot_level)

        self.collisions.update_player_bullets(dt)
        self.phase.update(dt, self)
        self.collisions.update_enemies(dt)
        self.collisions.update_enemy_bullets(dt)
        self.collisions.update_powerups(dt)

        for p in self.particles:
            p.update(dt, self)
        self.particles = [p for p in self.particles if not p.dead]
        self.hit_flash = max(0.0, self.hit_flash - 0.04)

        boss = self.boss
        if boss and boss.solid() and self.player.invuln <= 0 and boss.hurts(self.player):
            self.on_player_hit()
        return focus

    # ---------- desenho ----------
    def draw(self, surface, focus, always_show_hitbox):
        surface.fill(BG_COLOR)
        if self.hit_flash > 0:
            flash = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            flash.fill((255, 0, 60, int(self.hit_flash * 60)))
            surface.blit(flash, (0, 0))

        for group in (self.enemy_bullets, self.enemies):
            for e in group:
                e.draw(surface)
        if self.boss:
            self.boss.draw(surface, self.player)
        for group in (self.power_ups, self.player_bullets, self.particles):
            for e in group:
                e.draw(surface)
        self.player.draw(surface, self.elapsed, focus, always_show_hitbox, self.shield_charges, self.ship_id)
        draw_hud(surface, self)
