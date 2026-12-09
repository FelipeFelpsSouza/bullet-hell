"""Estados de menu: principal, pausa e opcoes."""
import sys

import pygame

from ..assets import font_small
from ..config import DIFFICULTIES, DIM_TEXT, HEIGHT, WIDTH
from ..ui.draw import text
from ..ui.menu import Menu
from .base import MenuState


class MainMenuState(MenuState):
    def build_menu(self):
        app = self.app
        items = [
            ("Novo Jogo", app.new_game),
            ("Carregar Jogo" + ("" if app.storage.has_save() else " (vazio)"), app.load_game),
            ("Naves", lambda: app.go("ships")),
            ("Ranking", lambda: app.go("ranking")),
            ("Opcoes", lambda: app.go("options")),
            ("Sair", app.quit),
        ]
        return Menu("BULLET HELL", items, footer="Setas/WASD ou mouse para mover - o tiro e automatico")

    def draw(self, surface):
        super().draw(surface)
        text(surface, font_small, f"Recorde: {int(self.app.settings['high_score'])}", DIM_TEXT, (WIDTH / 2, HEIGHT / 2 + 205))


class PausedState(MenuState):
    def __init__(self, app, playing):
        self.playing = playing
        super().__init__(app)

    def build_menu(self):
        return Menu("PAUSADO", [
            ("Continuar", self.resume),
            ("Salvar e voltar ao menu", self.save_and_exit),
            ("Sair sem salvar", lambda: self.app.go("main_menu")),
        ])

    def resume(self):
        self.app.state = self.playing

    def save_and_exit(self):
        self.app.storage.save_game(self.app.game.snapshot())
        self.app.go("main_menu")

    def on_escape(self):
        self.resume()

    def draw(self, surface):
        self.app.game.draw(surface, False, self.app.settings["show_hitbox_always"])
        super().draw(surface)


class OptionsState(MenuState):
    def build_menu(self):
        s = self.app.settings
        return Menu("OPCOES", [
            (f"Dificuldade: {s['difficulty']}", self.cycle_difficulty),
            (f"Mostrar hitbox sempre: {'Sim' if s['show_hitbox_always'] else 'Nao'}", self.toggle_hitbox),
            ("Voltar", self.back),
        ])

    def cycle_difficulty(self):
        s = self.app.settings
        s["difficulty"] = DIFFICULTIES[(DIFFICULTIES.index(s["difficulty"]) + 1) % len(DIFFICULTIES)]
        self.app.save_settings()
        self.refresh()

    def toggle_hitbox(self):
        s = self.app.settings
        s["show_hitbox_always"] = not s["show_hitbox_always"]
        self.app.save_settings()
        self.refresh()

    def back(self):
        self.app.save_settings()
        self.app.go("main_menu")

    def on_escape(self):
        self.back()
