#!/usr/bin/python
# -*- coding: utf-8 -*-

import pygame

from game_code.EnemyShot import EnemyShot
from game_code.Entity import Entity
from game_code.Const import ENTITY_SHOT_DELAY, ENTITY_SPEED, PLAYER_KEY_SHOOT, WIN_WIDTH
from game_code.PlayerShot import PlayerShot


class Enemy(Entity):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)
        self.shoot_delay = ENTITY_SHOT_DELAY[self.name]
    

    def move(self, ):
        self.rect.centerx -= ENTITY_SPEED[self.name] # velocidade das imagens

    def shoot(self):
        if self.shoot_delay > 0:
            self.shoot_delay -= 1
            return None

        self.shoot_delay = ENTITY_SHOT_DELAY[self.name]
        return EnemyShot(f'{self.name}Shot', position=(self.rect.left, self.rect.centery))