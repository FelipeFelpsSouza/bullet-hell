"""Fontes e naves (sprites). As naves so sao carregadas depois do display existir."""
import base64
import io

import pygame

from .ships_data import SHIP_DEFS

pygame.font.init()
font_big = pygame.font.SysFont("consolas", 40, bold=True)
font_med = pygame.font.SysFont("consolas", 23)
font_small = pygame.font.SysFont("consolas", 16)


class Ship:
    """Skin jogavel. Todas sao cosmeticas: hitbox e gameplay sao iguais."""

    def __init__(self, d, surface):
        self.id, self.name = d["id"], d["name"]
        self.unlock_pct, self.secret = d["unlock_pct"], d["secret"]
        self.w, self.h = d["w"], d["h"]
        self.surface = surface

    def is_unlocked(self, high_score, max_score):
        return self.unlock_pct == 0 or high_score >= max_score * self.unlock_pct / 100

    def points_needed(self, max_score):
        return int(max_score * self.unlock_pct / 100 + 0.999)


SHIPS = {}      # id -> Ship
SHIP_ORDER = [d["id"] for d in SHIP_DEFS]


def load_ships():
    """Chamar depois de pygame.display.set_mode()."""
    for d in SHIP_DEFS:
        try:
            raw = pygame.image.load(io.BytesIO(base64.b64decode(d["b64"]))).convert_alpha()
            SHIPS[d["id"]] = Ship(d, raw)
        except Exception as e:
            print("Aviso: falha ao carregar nave", d["id"], ":", e)


def get_ship(ship_id):
    return SHIPS.get(ship_id) or SHIPS.get(SHIP_ORDER[0])
