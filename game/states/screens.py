"""Telas simples: ranking, naves, digitar nome, e as telas de fim (game over / fase / vitoria)."""
import pygame

from ..assets import SHIP_ORDER, SHIPS, font_big, font_med, font_small
from ..config import ACCENT, BG_COLOR, DIM_TEXT, GOLD, HEIGHT, TEXT_COLOR, WIDTH
from ..scoring import MAX_POSSIBLE_SCORE
from ..ui.draw import dim_overlay, text
from .base import State


class RankingState(State):
    def on_event(self, event):
        if event.type == pygame.KEYDOWN and event.key in (pygame.K_ESCAPE, pygame.K_RETURN, pygame.K_SPACE):
            self.app.go("main_menu")

    def draw(self, surface):
        surface.fill(BG_COLOR)
        text(surface, font_big, "RANKING", ACCENT, (WIDTH / 2, 90))
        xs = [WIDTH / 2 - 220, WIDTH / 2 - 170, WIDTH / 2 + 30, WIDTH / 2 + 110]
        for h, x in zip(["#", "Nome", "Pontos", "Fase"], xs):
            surface.blit(font_small.render(h, True, ACCENT), (x, 170))
        ranking = self.app.storage.load_ranking()
        y = 198
        if not ranking:
            text(surface, font_small, "Nenhum recorde ainda", DIM_TEXT, (WIDTH / 2, y + 20))
        for i, entry in enumerate(ranking):
            row = [str(i + 1), entry["name"][:12], str(entry["score"]), entry.get("phase", "")[:14]]
            for val, x in zip(row, xs):
                surface.blit(font_small.render(val, True, TEXT_COLOR), (x, y))
            y += 26
        text(surface, font_small, "ESC ou Enter = voltar", DIM_TEXT, (WIDTH / 2, HEIGHT - 40))


class ShipsState(State):
    COLS, CARD_W, CARD_H, GAP = 3, 190, 150, 14

    def cards(self):
        grid_w = self.COLS * self.CARD_W + (self.COLS - 1) * self.GAP
        x0 = WIDTH / 2 - grid_w / 2
        out = []
        for i, ship_id in enumerate(SHIP_ORDER):
            ship = SHIPS.get(ship_id)
            if ship is None:
                continue
            rect = pygame.Rect(x0 + (i % self.COLS) * (self.CARD_W + self.GAP), 110 + (i // self.COLS) * (self.CARD_H + self.GAP), self.CARD_W, self.CARD_H)
            out.append((rect, ship, ship.is_unlocked(self.app.settings["high_score"], MAX_POSSIBLE_SCORE)))
        return out

    def leave(self):
        self.app.save_settings()
        self.app.go("main_menu")

    def on_event(self, event):
        if event.type == pygame.KEYDOWN and event.key in (pygame.K_ESCAPE, pygame.K_RETURN, pygame.K_SPACE):
            self.leave()

    def update(self, dt):
        if self.app.clicked:
            for rect, ship, unlocked in self.cards():
                if unlocked and rect.collidepoint(self.app.mouse_pos):
                    self.app.settings["selected_ship"] = ship.id
                    self.app.save_settings()
                    break

    def draw(self, surface):
        surface.fill(BG_COLOR)
        text(surface, font_big, "NAVES", ACCENT, (WIDTH / 2, 60))
        settings = self.app.settings
        cards = self.cards()
        for rect, ship, unlocked in cards:
            selected = settings.get("selected_ship") == ship.id
            hover = unlocked and rect.collidepoint(pygame.mouse.get_pos())
            pygame.draw.rect(surface, (0, 60, 60) if selected else (25, 25, 35), rect, border_radius=8)
            pygame.draw.rect(surface, ACCENT if (selected or hover) else (60, 60, 70), rect, 2, border_radius=8)
            if unlocked:
                scale = min(1.0, 60 / max(ship.w, ship.h))
                thumb = pygame.transform.smoothscale(ship.surface, (int(ship.w * scale), int(ship.h * scale)))
                surface.blit(thumb, (rect.centerx - thumb.get_width() / 2, rect.y + 16))
                text(surface, font_small, ship.name, TEXT_COLOR, (rect.centerx, rect.y + 100))
                if selected:
                    text(surface, font_small, "EQUIPADA", ACCENT, (rect.centerx, rect.y + 122))
            else:
                text(surface, font_med, "🔒", (150, 60, 60), (rect.centerx, rect.y + 40))
                text(surface, font_small, "???" if ship.secret else ship.name, (150, 150, 160), (rect.centerx, rect.y + 90))
                needed = ship.points_needed(MAX_POSSIBLE_SCORE)
                req = f"Secreta - {needed} pts" if ship.secret else f"Precisa {needed} pts"
                text(surface, font_small, req, (255, 130, 130), (rect.centerx, rect.y + 112))
        n_unlocked = sum(1 for _, _, u in cards if u)
        text(surface, font_small, f"{n_unlocked} / {len(SHIP_ORDER)} naves desbloqueadas - Recorde: {int(settings['high_score'])} pts", DIM_TEXT, (WIDTH / 2, HEIGHT - 55))
        text(surface, font_small, "ESC ou Enter = voltar", DIM_TEXT, (WIDTH / 2, HEIGHT - 30))


class EnterNameState(State):
    """Digitar o nome para o ranking. `next_state` e o nome do estado que vem depois."""

    def __init__(self, app, next_state):
        super().__init__(app)
        self.next_state = next_state
        self.name = ""

    def on_event(self, event):
        if event.type != pygame.KEYDOWN:
            return
        if event.key == pygame.K_RETURN:
            game = self.app.game
            self.app.storage.add_to_ranking(self.name.strip() or "Jogador", game.score, game.phase.name)
            self.app.storage.delete_save()
            self.app.go(self.next_state)
        elif event.key == pygame.K_BACKSPACE:
            self.name = self.name[:-1]
        elif event.key != pygame.K_ESCAPE and len(self.name) < 12 and event.unicode.isprintable():
            self.name += event.unicode

    def draw(self, surface):
        surface.fill(BG_COLOR)
        text(surface, font_big, "NOVO RECORDE!", GOLD, (WIDTH / 2, HEIGHT / 2 - 120))
        text(surface, font_med, f"Pontuacao: {int(self.app.game.score)}", TEXT_COLOR, (WIDTH / 2, HEIGHT / 2 - 60))
        box = pygame.Rect(0, 0, 300, 46)
        box.center = (WIDTH / 2, HEIGHT / 2)
        pygame.draw.rect(surface, ACCENT, box, 2, border_radius=8)
        text(surface, font_med, self.name or "_", TEXT_COLOR, box.center)
        text(surface, font_small, "Digite seu nome e pressione Enter", DIM_TEXT, (WIDTH / 2, HEIGHT / 2 + 50))


class OverlayState(State):
    """Tela escura sobre a partida congelada. Enter/Espaco chama on_confirm()."""

    def on_event(self, event):
        if self.confirm_key(event):
            self.on_confirm()

    def on_confirm(self):
        self.app.go("main_menu")

    def draw(self, surface):
        self.app.game.draw(surface, False, self.app.settings["show_hitbox_always"])
        dim_overlay(surface)
        self.draw_overlay(surface)

    def draw_overlay(self, surface):
        pass


class GameOverState(OverlayState):
    def draw_overlay(self, surface):
        game = self.app.game
        text(surface, font_big, "VOCE FOI ATINGIDO", ACCENT, (WIDTH / 2, HEIGHT / 2 - 130))
        lines = [f"Fase alcancada: {game.phase.name}", f"Pontuacao final: {int(game.score)}",
                 f"Recorde: {int(self.app.settings['high_score'])}", "", "Enter = voltar ao menu"]
        for i, line in enumerate(lines):
            text(surface, font_med, line, TEXT_COLOR, (WIDTH / 2, HEIGHT / 2 - 30 + i * 32))


class VictoryState(OverlayState):
    def draw_overlay(self, surface):
        game = self.app.game
        text(surface, font_big, "VOCE VENCEU!", ACCENT, (WIDTH / 2, HEIGHT / 2 - 100))
        lines = [f"Pontuacao final: {int(game.score)}", f"Recorde: {int(self.app.settings['high_score'])}", "", "Enter = voltar ao menu"]
        for i, line in enumerate(lines):
            text(surface, font_med, line, TEXT_COLOR, (WIDTH / 2, HEIGHT / 2 - 10 + i * 32))


class PhaseCompleteState(OverlayState):
    def on_confirm(self):
        game = self.app.game
        if game.phase.is_last:
            self.app.end_run("victory")
        else:
            game.next_phase()
            self.app.go("playing")

    def draw_overlay(self, surface):
        game = self.app.game
        title = font_big.render(f"{game.phase.name} - COMPLETA", True, ACCENT)
        if title.get_width() > WIDTH - 40:
            title = pygame.transform.smoothscale(title, (WIDTH - 40, title.get_height()))
        surface.blit(title, title.get_rect(center=(WIDTH / 2, HEIGHT / 2 - 100)))
        text(surface, font_med, f"Pontuacao: {int(game.score)}", TEXT_COLOR, (WIDTH / 2, HEIGHT / 2 - 20))
        text(surface, font_small, "Enter = continuar", DIM_TEXT, (WIDTH / 2, HEIGHT / 2 + 30))
