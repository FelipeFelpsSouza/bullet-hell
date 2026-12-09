"""Definicao das fases (so dados). Os chefes sao classes em entities/bosses/."""

PHASES = [
    {
        "name": "Fase 1 - Vanguarda",
        "waves": [
            {"type": "drifter", "count": 4, "hp": 3, "interval": 0.5},
            {"type": "diver", "count": 5, "hp": 2, "interval": 0.35},
        ],
        "boss": {"kind": "sentinel", "hp": 45},
    },
    {
        "name": "Fase 2 - Enxame",
        "waves": [
            {"type": "diver", "count": 6, "hp": 3, "interval": 0.3},
            {"type": "shooter", "count": 3, "hp": 6, "interval": 0.9},
            {"type": "drifter", "count": 5, "hp": 4, "interval": 0.4},
            {"type": "diver", "count": 6, "hp": 3, "interval": 0.28},
        ],
        "boss": {"kind": "spiral", "hp": 85},
    },
    {
        "name": "Fase 3 - Tempestade",
        "waves": [
            {"type": "kamikaze", "count": 5, "hp": 1, "interval": 0.4},
            {"type": "drifter", "count": 6, "hp": 5, "interval": 0.35},
            {"type": "shooter", "count": 4, "hp": 7, "interval": 0.7},
            {"type": "diver", "count": 8, "hp": 4, "interval": 0.22},
            {"type": "kamikaze", "count": 6, "hp": 1, "interval": 0.3},
        ],
        "boss": {"kind": "core", "hp": 140},
    },
    {
        "name": "Fase 4 - Corredor de Fogo",
        "waves": [
            {"type": "shooter", "count": 5, "hp": 8, "interval": 0.6},
            {"type": "kamikaze", "count": 8, "hp": 1, "interval": 0.25},
            {"type": "drifter", "count": 7, "hp": 6, "interval": 0.3},
            {"type": "diver", "count": 9, "hp": 5, "interval": 0.2},
        ],
        "boss": {"kind": "colossus", "hp": 190},
    },
    {
        "name": "Fase 5 - Abismo Estelar",
        "waves": [
            {"type": "diver", "count": 10, "hp": 5, "interval": 0.18},
            {"type": "shooter", "count": 6, "hp": 9, "interval": 0.55},
            {"type": "kamikaze", "count": 10, "hp": 2, "interval": 0.22},
            {"type": "drifter", "count": 8, "hp": 7, "interval": 0.28},
            {"type": "shooter", "count": 5, "hp": 9, "interval": 0.5},
        ],
        "boss": {"kind": "herald", "hp": 240},
    },
    {
        "name": "Fase 6 - Última Barreira",
        "waves": [
            {"type": "kamikaze", "count": 12, "hp": 2, "interval": 0.2},
            {"type": "shooter", "count": 8, "hp": 10, "interval": 0.45},
            {"type": "diver", "count": 12, "hp": 6, "interval": 0.16},
            {"type": "drifter", "count": 10, "hp": 8, "interval": 0.25},
            {"type": "shooter", "count": 8, "hp": 10, "interval": 0.4},
            {"type": "kamikaze", "count": 10, "hp": 2, "interval": 0.18},
        ],
        "boss": {"kind": "singularity", "hp": 320},
    },
]
