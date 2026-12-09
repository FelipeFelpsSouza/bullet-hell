"""
Bullet Hell - Python / Pygame
Execute:  python main.py        (requer: pip install pygame)

Menu: setas/WASD + Enter, ou mouse.
Jogo: setas/WASD ou mouse para mover; tiro automatico; Shift = foco (movimento lento);
      ESC = pausar.
"""
from game.app import App

if __name__ == "__main__":
    App().run()
