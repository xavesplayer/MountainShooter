#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame

from game_code.entity import Entity
from game_code.entityFactory import EntityFactory

class Level:
    def __init__(self, window, name, game_mode):
        self.window = window
        self.name = name
        self.game_mode = game_mode
        self.entity_list: list[Entity] = []
        self.entity_list.extend(EntityFactory.get_entity('Level1Bg'))

    def run(self):
        while True:
            for ent in self.entity_list:
                self.window.blit(source=ent.surf, dest=ent.rect) # blit para desenhar imagem na tela
                ent.move()
            pygame.display.flip()
