"""Classe base de tudo que existe na tela."""
import math

from ..config import HEIGHT, WIDTH

FAR = 10 ** 6


class Entity:
    # margens alem da tela antes de ser descartada: (esq, dir, topo, base)
    BOUNDS = (40, 40, 40, 40)

    def __init__(self, x, y, radius):
        self.x, self.y, self.radius = x, y, radius

    def distance_to(self, other):
        return math.hypot(self.x - other.x, self.y - other.y)

    def touches(self, other, extra=0.0):
        return self.distance_to(other) < self.radius + other.radius + extra

    def hurts(self, player, extra=0.0):
        """Colisao com o jogador usa a hitbox pequena dele (hit_radius)."""
        return self.distance_to(player) < self.radius + player.hit_radius + extra

    def offscreen(self):
        left, right, top, bottom = self.BOUNDS
        return self.x < -left or self.x > WIDTH + right or self.y < -top or self.y > HEIGHT + bottom

    def update(self, dt, game):
        pass

    def draw(self, surface):
        pass
