"""Pequeno helper para desenhar o corpo do chefe numa superficie transparente centrada."""
import math

import pygame


class BodyPainter:
    def __init__(self, size):
        self.c = size // 2
        self.surf = pygame.Surface((size, size), pygame.SRCALPHA)

    def circle(self, color, x, y, r):
        pygame.draw.circle(self.surf, color, (int(self.c + x), int(self.c + y)), max(1, int(r)))

    def polygon(self, color, pts, rot=0.0):
        cs, sn = math.cos(rot), math.sin(rot)
        pygame.draw.polygon(self.surf, color, [(self.c + x * cs - y * sn, self.c + x * sn + y * cs) for x, y in pts])

    def rect(self, color, x, y, w, h):
        pygame.draw.rect(self.surf, color, (self.c + x, self.c + y, w, h))

    def ellipse(self, color, x, y, w, h):
        pygame.draw.ellipse(self.surf, color, (self.c + x - w / 2, self.c + y - h / 2, w, h))

    def line(self, color, a, b, width=1):
        pygame.draw.line(self.surf, color, (self.c + a[0], self.c + a[1]), (self.c + b[0], self.c + b[1]), width)

    def outline_circle(self, color, x, y, r, width):
        pygame.draw.circle(self.surf, color, (int(self.c + x), int(self.c + y)), int(r), width)

    def polyline(self, color, pts, width=1):
        pygame.draw.lines(self.surf, color, False, [(self.c + x, self.c + y) for x, y in pts], width)

    def ring(self, color, rx, ry, rot_deg, width):
        """Elipse vazada girada (usada nos aneis da Singularidade)."""
        size = self.surf.get_width()
        tmp = pygame.Surface((size, size), pygame.SRCALPHA)
        pygame.draw.ellipse(tmp, color, (self.c - rx, self.c - ry, rx * 2, ry * 2), width)
        tmp = pygame.transform.rotate(tmp, rot_deg)
        self.surf.blit(tmp, tmp.get_rect(center=(self.c, self.c)))
