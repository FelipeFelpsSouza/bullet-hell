"""Helpers de desenho de texto/overlay."""
import pygame

from ..config import HEIGHT, WIDTH


def text(surface, font, string, color, center):
    s = font.render(string, True, color)
    surface.blit(s, s.get_rect(center=center))


def dim_overlay(surface, alpha=190):
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, alpha))
    surface.blit(overlay, (0, 0))
