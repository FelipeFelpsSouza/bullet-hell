"""Collisions: atualiza projeteis/inimigos/power-ups da partida e resolve os contatos."""


class Collisions:
    def __init__(self, game):
        self.game = game

    def update_player_bullets(self, dt):
        g = self.game
        alive = []
        for b in g.player_bullets:
            b.update(dt, g)
            if b.offscreen():
                continue
            if not self._bullet_hits_target(b):
                alive.append(b)
        g.player_bullets = alive

    def _bullet_hits_target(self, b):
        g = self.game
        for en in g.enemies:
            if b.touches(en):
                if en.take_hit():
                    g.kill_enemy(en)
                    g.enemies.remove(en)
                return True
        boss = g.boss
        if boss and b.touches(boss):
            if boss.take_hit():
                g.kill_boss()
            return True
        return False

    def update_enemies(self, dt):
        g = self.game
        for en in g.enemies[:]:
            en.update(dt, g)
            if en.offscreen():
                g.enemies.remove(en)
                continue
            en.try_fire(g)
            if g.player.invuln <= 0 and en.hurts(g.player, 3):
                g.on_player_hit()
                if en.DIES_ON_CONTACT and en in g.enemies:
                    g.enemies.remove(en)

    def update_enemy_bullets(self, dt):
        g = self.game
        alive = []
        for b in g.enemy_bullets:
            b.update(dt, g)
            if b.offscreen():
                continue
            if g.player.invuln <= 0 and b.hurts(g.player):
                g.on_player_hit()
                continue
            alive.append(b)
        g.enemy_bullets = alive

    def update_powerups(self, dt):
        g = self.game
        alive = []
        for p in g.power_ups:
            p.update(dt, g)
            if p.offscreen():
                continue
            if p.touches(g.player):
                g.apply_powerup(p.kind)
                continue
            alive.append(p)
        g.power_ups = alive
