#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame
from game_code import Menu
from game_code.const import WIN_WIDTH, WIN_HEIGHT

class Game:
    def __init__(self):
        pygame.init()
        self.window = pygame.display.set_mode(size=(WIN_WIDTH, WIN_HEIGHT))

    def run(self):
        menu = Menu(self.window)
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
            
            menu.run()
        
        pygame.quit()
        quit()


