#!/usr/bin/python
# -*- coding: utf-8 -*-

import random

from game_code.Background import Background
from game_code.Const import WIN_HEIGHT, WIN_WIDTH
from game_code.Player import Player
from game_code.Enemy import Enemy


class EntityFactory:

    @staticmethod
    def get_entity(entity_name: str, position=(0, 0)):
        match entity_name:
            case 'Level1Bg':
                list_bg = []
                for i in range(7): #lvl1 BG images
                    list_bg.append(Background(f'Level1Bg{i}', position))
                    list_bg.append(Background(f'Level1Bg{i}', position=(WIN_WIDTH, 0)))
                return list_bg
            case 'Level2Bg':
                    list_bg = []
                    for i in range(5): #lvl2 BG images
                        list_bg.append(Background(f'Level2Bg{i}', position))
                        list_bg.append(Background(f'Level2Bg{i}', position=(WIN_WIDTH, 0)))
                    return list_bg
            case 'Player1':
                return Player('Player1', (10, WIN_HEIGHT / 2 - 30))
            case 'Player2':
                return Player('Player2', (10, WIN_HEIGHT / 2 + 30))
            case 'Enemy1':
                return Enemy('Enemy1', (WIN_WIDTH + 10, random.randint(40, WIN_HEIGHT - 40)))
            case 'Enemy2':
                return Enemy('Enemy2', (WIN_WIDTH + 10, random.randint(40, WIN_HEIGHT - 40)))
            