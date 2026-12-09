"""BossAttacks (mixin): biblioteca de ataques reutilizaveis dos chefes.

Cada ataque e um metodo `atk_<nome>(game)`; Boss._run_attacks os encontra pelo nome
listado em ATTACKS. Assume que a classe que o usa tem x, y, COLOR, COLOR2, enraged e effects."""
import math
import random

from ... import patterns
from ...config import WIDTH
from ..projectiles import EnemyBullet
from .effects import BeamWarning, FlowerStream, WallStream


class BossAttacks:
    def n(self, k, game):
        """Quantidade de balas: escala com a dificuldade e com a furia."""
        return max(2, round(k * game.d["count"]) + (2 if self.enraged else 0))

    def spawn(self, game, x, y, vx, vy, r, color, **kw):
        game.enemy_bullets.append(EnemyBullet(x, y, vx, vy, r, color, born=game.elapsed, **kw))

    def atk_ring(self, game):
        patterns.ring(game.enemy_bullets, self.x, self.y, self.n(16, game), 2.0 * game.d["bullet"], self.COLOR, game.elapsed)

    def atk_aimed(self, game):
        patterns.aimed(game.enemy_bullets, self.x, self.y, self.n(5, game), 0.16, 3.6 * game.d["bullet"], (255, 204, 51), game.player, game.elapsed)

    def atk_fan(self, game):
        patterns.aimed(game.enemy_bullets, self.x, self.y, self.n(7, game), 0.2, 3.0 * game.d["bullet"], self.COLOR2, game.player, game.elapsed)

    def atk_flower(self, game):
        arms = (4 if self.enraged else 3) + (1 if game.d["count"] > 1.2 else 0)
        self.effects.append(FlowerStream(arms, 0.07 if self.enraged else 0.1, 2.3 * game.d["bullet"], self.COLOR2))

    def atk_rain(self, game):
        m = self.n(12, game) + 4
        for i in range(m):
            self.spawn(game, (i + random.random()) / m * WIDTH, -10, 0, (2 + random.random() * 1.5) * game.d["bullet"], 5, (255, 204, 102))

    def atk_wall(self, game):
        for w in range(2 if self.enraged else 1):
            self.effects.append(WallStream(delay=w * 0.9))

    def atk_beam(self, game):
        count = max(2, round(2 * game.d["count"]) + (1 if self.enraged else 0))
        for i in range(count):
            self.effects.append(BeamWarning(game.player.x if i == 0 else random.uniform(30, WIDTH - 30)))

    def atk_homing(self, game):
        m = max(2, round(3 * game.d["count"]) + (1 if self.enraged else 0))
        sp = game.d["bullet"]
        for i in range(m):
            a = math.pi / 2 + (i - (m - 1) / 2) * 0.6
            self.spawn(game, self.x, self.y, math.cos(a) * 1.8 * sp, math.sin(a) * 1.8 * sp, 8, (255, 102, 255),
                       homing=True, hlife=3.2, hturn=1.1 + sp * 0.3)
