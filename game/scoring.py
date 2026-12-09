"""Pontuacao maxima teorica (usada nos marcos de desbloqueio das naves)."""
from .config import BOSS_POINTS
from .entities.enemies import ENEMY_TYPES
from .phases import PHASES


def compute_max_possible_score():
    total = 0
    for phase in PHASES:
        for wave in phase["waves"]:
            total += ENEMY_TYPES[wave["type"]].POINTS * wave["count"]
        total += BOSS_POINTS
    return total


MAX_POSSIBLE_SCORE = compute_max_possible_score()
