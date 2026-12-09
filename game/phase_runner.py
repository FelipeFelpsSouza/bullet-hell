"""Controla o fluxo de uma fase: ondas de inimigos -> chefe -> fase completa."""
from .entities.bosses import create_boss
from .entities.enemies import create_enemy
from .phases import PHASES


class PhaseRunner:
    WAVES, BOSS, COMPLETE = "waves", "boss", "complete"

    def __init__(self, index=0):
        self.index = index
        self.reset()

    def reset(self):
        self.wave_index = 0
        self.spawned = 0
        self.timer = 0.0
        self.state = self.WAVES
        self.boss = None

    @property
    def data(self):
        return PHASES[self.index]

    @property
    def name(self):
        return self.data["name"]

    @property
    def is_complete(self):
        return self.state == self.COMPLETE

    @property
    def is_last(self):
        return self.index >= len(PHASES) - 1

    def finish_boss(self):
        self.boss = None
        self.state = self.COMPLETE

    def update(self, dt, game):
        if self.state == self.WAVES:
            self._update_waves(dt, game)
        elif self.state == self.BOSS and self.boss:
            self.boss.update(dt, game)

    def _update_waves(self, dt, game):
        waves = self.data["waves"]
        if self.wave_index >= len(waves):
            self.state = self.BOSS
            self.boss = create_boss(self.data["boss"], game.d)
            return
        wave = waves[self.wave_index]
        d = game.d
        count = max(1, round(wave["count"] * d["wave_n"]))
        self.timer += dt
        if self.spawned < count and self.timer > wave["interval"] * d["spawn"]:
            self.timer = 0
            enemy = create_enemy(wave["type"], wave["hp"], d)
            # a onda inteira vale o mesmo em qualquer dificuldade (mantem os marcos das naves justos)
            enemy.points = enemy.POINTS * wave["count"] / count
            game.enemies.append(enemy)
            self.spawned += 1
        if self.spawned >= count and not game.enemies:
            self.wave_index += 1
            self.spawned = 0
            self.timer = 0
