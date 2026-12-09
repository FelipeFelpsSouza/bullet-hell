"""App: janela, loop principal e transicoes entre estados."""
import sys

import pygame

from . import assets
from .config import FPS, HEIGHT, WIDTH
from .persistence import Storage
from .session import GameSession
from .states.menus import MainMenuState, OptionsState, PausedState
from .states.playing import PlayingState
from .states.screens import (EnterNameState, GameOverState, PhaseCompleteState, RankingState,
                             ShipsState, VictoryState)

MOVE_KEYS = (pygame.K_LEFT, pygame.K_RIGHT, pygame.K_UP, pygame.K_DOWN, pygame.K_a, pygame.K_d, pygame.K_w, pygame.K_s)

# nome -> classe (estados que so precisam do app). Os demais sao criados em go().
STATES = {
    "main_menu": MainMenuState, "options": OptionsState, "ranking": RankingState, "ships": ShipsState,
    "playing": PlayingState, "game_over": GameOverState, "victory": VictoryState, "phase_complete": PhaseCompleteState,
}


class App:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Bullet Hell")
        assets.load_ships()
        self.clock = pygame.time.Clock()
        self.storage = Storage()
        self.settings = self.storage.load_settings()
        self.game = None
        self.control_mode = None     # 'keyboard' | 'mouse' | None (evita briga entre os dois)
        self.mouse_pos, self.clicked = (0, 0), False
        self.state = MainMenuState(self)

    # ---------- transicoes ----------
    def go(self, name):
        self.state = STATES[name](self)

    def save_settings(self):
        self.storage.save_settings(self.settings)

    def new_game(self):
        self.game = GameSession(difficulty=self.settings["difficulty"], ship_id=self.settings.get("selected_ship", "plane"))
        self.storage.delete_save()
        self.control_mode = None
        self.go("playing")

    def load_game(self):
        data = self.storage.load_game()
        if data:
            self.game = GameSession.restore(data, self.settings)
            self.control_mode = None
            self.go("playing")

    def end_run(self, result):
        """Fim da partida ('game_over' ou 'victory'): atualiza recorde e pede o nome se entrou no ranking."""
        score = self.game.score
        if score > self.settings["high_score"]:
            self.settings["high_score"] = score
            self.save_settings()
        if score > 0 and self.storage.ranking_qualifies(score):
            self.state = EnterNameState(self, result)
        else:
            self.storage.delete_save()
            self.go(result)

    def quit(self):
        pygame.quit()
        sys.exit()

    # ---------- loop ----------
    def run(self):
        while True:
            dt = self.clock.tick(FPS) / 1000.0
            self.mouse_pos = pygame.mouse.get_pos()
            self.clicked = False

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.quit()
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    self.clicked = True
                if event.type == pygame.MOUSEMOTION and self.state.tracks_mouse:
                    self.control_mode = "mouse"
                if event.type == pygame.KEYDOWN and event.key in MOVE_KEYS:
                    self.control_mode = "keyboard"
                self.state.on_event(event)

            self.state.update(dt)
            self.state.draw(self.screen)
            pygame.display.flip()
