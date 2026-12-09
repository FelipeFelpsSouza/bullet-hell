"""Padroes de bala reutilizaveis. Cada funcao adiciona balas na lista `bullets`."""
import math
import random

from .entities.projectiles import EnemyBullet


def ring(bullets, cx, cy, count, speed, color, born, radius=5):
    offset = random.uniform(0, math.pi * 2)
    for i in range(count):
        a = offset + (i / count) * math.pi * 2
        bullets.append(EnemyBullet(cx, cy, math.cos(a) * speed, math.sin(a) * speed, radius, color, born=born))


def aimed(bullets, cx, cy, count, spread, speed, color, target, born):
    base = math.atan2(target.y - cy, target.x - cx)
    for i in range(count):
        a = base + (i - (count - 1) / 2) * spread
        bullets.append(EnemyBullet(cx, cy, math.cos(a) * speed, math.sin(a) * speed, 5, color, born=born))
