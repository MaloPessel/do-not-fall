import pygame
from bat import Bat
from player import Player
from Plateau import*


class Jeu:

    def __init__(self):
        self.all_player = pygame.sprite.Group
        self.player = Player(self)
        self.all_player.add(self.player)
        self.all_bat = pygame.sprite.Group()
        self.bat = Bat(self)
        self.all_bat.add(self.bat)
        self.spawn_bat()

    #Fonction qui gère les collisions
    def collision(self, sprite, group):
        return pygame.sprite.spritecollide(sprite, group, False, pygame.sprite.collide_mask)

    #Fonction qui permet à la chauve-souris d'apparaitre
    def spawn_bat(self):
        bat = Bat(self)
        self.all_bat.add(bat)
