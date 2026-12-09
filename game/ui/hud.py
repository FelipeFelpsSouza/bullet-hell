"""HUD da partida (vida, pontos, power-ups, barra do chefe)."""
import pygame

from ..assets import font_small
from ..config import GOLD, MAX_HP, WIDTH
from ..phases import PHASES


def _text(surface, text, color, pos):
    surface.blit(font_small.render(text, True, color), pos)


def draw_hud(surface, game):
    hp = max(game.player.hp, 0)
    _text(surface, "Vida: " + "* " * hp + ". " * (MAX_HP - hp), (255, 100, 130), (12, 10))
    _text(surface, f"Pontos: {int(game.score)}", (200, 255, 255), (12, 34))
    _text(surface, f"Fase: {game.phase.index + 1} / {len(PHASES)}", (200, 255, 255), (12, 56))

    powers = []
    if game.shot_level > 0:
        powers.append(f"Tiro Nv.{game.shot_level + 1}")
    if game.fire_level > 0:
        powers.append(f"Cadencia Nv.{game.fire_level}")
    if game.shield_charges > 0:
        powers.append(f"Escudo x{game.shield_charges}")
    if powers:
        _text(surface, " | ".join(powers), GOLD, (12, 78))

    _text(surface, f"Dificuldade: {game.difficulty}", (150, 150, 170), (12, 100))
    _text(surface, "ESC = pausar", (100, 100, 120), (WIDTH - 130, 10))

    boss = game.boss
    if boss:
        bar_w = 320
        bar_x = WIDTH / 2 - bar_w / 2
        pygame.draw.rect(surface, (60, 20, 20), (bar_x, 10, bar_w, 14), border_radius=7)
        pct = max(boss.hp, 0) / boss.max_hp
        pygame.draw.rect(surface, (255, 85, 85), (bar_x, 10, bar_w * pct, 14), border_radius=7)
        name = font_small.render(boss.NAME, True, (255, 150, 150))
        surface.blit(name, name.get_rect(center=(WIDTH / 2, 34)))
