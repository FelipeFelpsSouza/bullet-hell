"""Maquina de estados: cada tela e uma classe State. O App troca de estado com app.go()."""
from abc import ABC, abstractmethod

import pygame

from ..ui.menu import Menu


class State:
    tracks_mouse = False   # True: mover o mouse assume o controle da nave

    def __init__(self, app):
        self.app = app

    def on_event(self, event):
        pass

    def update(self, dt):
        pass

    def draw(self, surface):
        pass

    @staticmethod
    def confirm_key(event):
        return event.type == pygame.KEYDOWN and event.key in (pygame.K_RETURN, pygame.K_SPACE)


class MenuState(State, ABC):
    """Estado baseado em um Menu. Subclasses implementam build_menu() e (opcional) on_escape()."""

    def __init__(self, app):
        super().__init__(app)
        self.menu = self.build_menu()

    @abstractmethod
    def build_menu(self) -> Menu:
        """Cada menu monta a sua lista de itens."""

    def refresh(self):
        selected = self.menu.selected
        self.menu = self.build_menu()
        self.menu.selected = selected

    def on_escape(self):
        pass

    def on_event(self, event):
        if event.type != pygame.KEYDOWN:
            return
        if event.key == pygame.K_ESCAPE:
            self.on_escape()
            return
        action = self.menu.handle_key(event.key)
        if action:
            action()

    def update(self, dt):
        action = self.menu.handle_mouse(self.app.mouse_pos, self.app.clicked)
        if action:
            action()

    def draw(self, surface):
        self.menu.draw(surface)
