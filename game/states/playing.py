import pygame

from .base import State
from .menus import PausedState


class PlayingState(State):
    tracks_mouse = True

    def __init__(self, app):
        super().__init__(app)
        self.focus = False

    def on_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.app.state = PausedState(self.app, self)

    def update(self, dt):
        app, game = self.app, self.app.game
        self.focus = game.update(dt, pygame.key.get_pressed(), app.mouse_pos, app.control_mode)
        if not game.alive:
            app.end_run("game_over")
        elif game.phase.is_complete:
            app.go("phase_complete")

    def draw(self, surface):
        self.app.game.draw(surface, self.focus, self.app.settings["show_hitbox_always"])
