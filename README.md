# Bullet Hell (Python / Pygame)

Jogo de nave estilo bullet hell feito como projeto da faculdade, com
programação orientada a objetos. Desvie de centenas de balas, derrote ondas
de inimigos e 6 chefes, e desbloqueie novas naves com a sua pontuação.

Também existe uma versão jogável no navegador neste repositório
(`index.html`), usada no QR code da apresentação do projeto.

## Capturas

| Menu | Jogabilidade |
|---|---|
| ![Menu principal](screenshots/menu.png) | ![Onda de inimigos](screenshots/gameplay.png) |

| Chefe: Sentinela (fase 1) | Chefe: Núcleo Colapsante (fase 3) |
|---|---|
| ![Chefe Sentinela](screenshots/boss1.png) | ![Chefe Núcleo Colapsante](screenshots/boss3.png) |

| Chefe: Singularidade (fase 6) | Onda densa no Difícil |
|---|---|
| ![Chefe Singularidade](screenshots/boss6.png) | ![Onda com muitos tiros](screenshots/waves.png) |

## Como jogar

- **Mover:** setas ou WASD, ou o mouse
- **Tiro:** automático
- **Shift:** foco — movimento lento e hitbox visível
- **ESC:** pausar

## Como rodar

```bash
pip install pygame
python main.py
```

## O jogo

- **6 fases** com ondas de inimigos e um chefe no final de cada uma:
  Sentinela, Guardiã Espiral, Núcleo Colapsante, Colosso Blindado, Arauto do
  Vácuo e Singularidade. Todos entram em fúria com metade da vida.
- **4 tipos de inimigo** — Drifter, Shooter, Diver e Kamikaze — com padrões
  de tiro próprios, incluindo balas onduladas e perseguidoras.
- **3 dificuldades** (Fácil, Normal e Difícil) que mudam vários parâmetros do
  jogo ao mesmo tempo.
- **Power-ups:** tiro espalhado, cadência, vida e escudo.
- **7 naves desbloqueáveis** por pontuação, com sprites próprios.
- **Ranking** dos 5 melhores resultados e salvamento da partida, em JSON.

## Estrutura

```
main.py                  ponto de entrada
game/
  config.py              constantes, cores, dificuldade
  phases.py              fases (só dados)        scoring.py   pontuação máxima
  assets.py              fontes e naves (Ship)   persistence.py  saves (pasta saves/)
  patterns.py            padrões de bala         phase_runner.py ondas -> chefe -> fim
  session.py             GameSession (partida, colisões, power-ups)
  entities/              Entity -> Bullet/EnemyBullet/PlayerBullet, Particle, PowerUp, Player
    enemies.py           Enemy -> Descender(Drifter, Shooter), Diver, Kamikaze
    bosses/              Boss (base + biblioteca de ataques) -> 6 chefes, um arquivo cada
  states/                State -> MenuState(MainMenu, Paused, Options), Playing, telas
  ui/                    Menu, HUD, helpers de desenho
  app.py                 App: janela, loop e transições
```

O projeto foi refatorado a partir de uma versão em arquivo único para esta
estrutura em pastas, separando responsabilidades por módulo.
