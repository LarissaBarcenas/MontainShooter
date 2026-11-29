#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame

from Const import ENTITY_SPEED, WIN_WIDTH, ENTITY_SHOT_DELAY
from Entity import Entity
from EnemyShot import EnemyShot


class Enemy(Entity):

    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)
        self.last_shot = pygame.time.get_ticks()
        self.shot_delay = 2000  # 2 segundos

    def move(self, ):
        self.rect.centerx -= ENTITY_SPEED[self.name]

    def shoot(self):
        current_time = pygame.time.get_ticks()

        if current_time - self.last_shot >= self.shot_delay:
            self.last_shot = current_time
            return EnemyShot(
                name=f'{self.name}Shot',
                position=(self.rect.centerx, self.rect.centery)
            )

        return None