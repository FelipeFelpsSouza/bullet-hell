"""Chefes. `BOSS_TYPES` liga o campo "kind" das fases a cada classe."""
from .colossus import ArmoredColossus
from .core import CollapsingCore
from .herald import VoidHerald
from .sentinel import Sentinel
from .singularity import Singularity
from .spiral import SpiralGuardian

BOSS_TYPES = {
    "sentinel": Sentinel,
    "spiral": SpiralGuardian,
    "core": CollapsingCore,
    "colossus": ArmoredColossus,
    "herald": VoidHerald,
    "singularity": Singularity,
}


def create_boss(cfg, d):
    return BOSS_TYPES[cfg["kind"]](cfg["hp"], d)
