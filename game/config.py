"""Constantes globais do jogo: tamanho da tela, cores, dificuldade e power-ups."""
import os

WIDTH, HEIGHT = 700, 800
FPS = 60

MAX_HP = 3
MAX_SHOT_LEVEL = 2
MAX_FIRE_LEVEL = 4
MAX_SHIELD = 3
RANKING_SIZE = 5
BOSS_POINTS = 500

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAVE_DIR = os.path.join(ROOT_DIR, "saves")

BG_COLOR = (5, 5, 12)
ACCENT = (0, 255, 255)
HIT_COLOR = (255, 255, 255)
TEXT_COLOR = (220, 220, 230)
DIM_TEXT = (120, 120, 140)
GOLD = (255, 204, 102)

DIFFICULTIES = ["Facil", "Normal", "Dificil"]
# Cada nivel muda varios aspectos do jogo (nao so a velocidade dos tiros).
DIFF = {
    "Facil":   dict(hp=0.7, boss_hp=0.7, bullet=0.8, fire=0.7, count=0.75, boss_rate=0.75, spawn=1.25, wave_n=0.8, kami_speed=0.8, kami_turn=1.1, drop=0.26, gap=150),
    "Normal":  dict(hp=1.0, boss_hp=1.0, bullet=1.0, fire=1.0, count=1.0, boss_rate=1.0, spawn=1.0, wave_n=1.0, kami_speed=1.0, kami_turn=1.7, drop=0.18, gap=120),
    "Dificil": dict(hp=1.6, boss_hp=1.6, bullet=1.3, fire=1.6, count=1.4, boss_rate=1.45, spawn=0.7, wave_n=1.35, kami_speed=1.3, kami_turn=2.8, drop=0.10, gap=95),
}

POWERUP_TYPES = ["spread", "rapidfire", "life", "shield"]
POWERUP_COLORS = {"spread": (255, 170, 51), "rapidfire": (255, 238, 85), "life": (255, 85, 119), "shield": (85, 204, 255)}
POWERUP_LETTERS = {"spread": "S", "rapidfire": "R", "life": "+", "shield": "E"}
