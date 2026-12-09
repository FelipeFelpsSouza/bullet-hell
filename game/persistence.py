"""Salvar/carregar opcoes, jogo e ranking em JSON (pasta saves/)."""
import json
import os

from .config import RANKING_SIZE, SAVE_DIR

DEFAULT_SETTINGS = {"difficulty": "Normal", "show_hitbox_always": False, "high_score": 0, "selected_ship": "plane"}


class Storage:
    def __init__(self, folder=SAVE_DIR):
        self.folder = folder

    def _path(self, name):
        return os.path.join(self.folder, name)

    def _read(self, name, default):
        try:
            with open(self._path(name), "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return default

    def _write(self, name, data):
        try:
            os.makedirs(self.folder, exist_ok=True)
            with open(self._path(name), "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print("Erro ao salvar", name, ":", e)

    # opcoes
    def load_settings(self):
        return {**DEFAULT_SETTINGS, **self._read("settings.json", {})}

    def save_settings(self, settings):
        self._write("settings.json", settings)

    # jogo salvo
    def has_save(self):
        return os.path.exists(self._path("save.json"))

    def load_game(self):
        return self._read("save.json", None)

    def save_game(self, data):
        self._write("save.json", data)

    def delete_save(self):
        try:
            os.remove(self._path("save.json"))
        except OSError:
            pass

    # ranking
    def load_ranking(self):
        return self._read("ranking.json", [])

    def ranking_qualifies(self, score):
        ranking = self.load_ranking()
        return len(ranking) < RANKING_SIZE or score > ranking[-1]["score"]

    def add_to_ranking(self, name, score, phase_label):
        ranking = self.load_ranking()
        ranking.append({"name": name or "Jogador", "score": int(score), "phase": phase_label})
        ranking.sort(key=lambda r: r["score"], reverse=True)
        ranking = ranking[:RANKING_SIZE]
        self._write("ranking.json", ranking)
        return ranking
