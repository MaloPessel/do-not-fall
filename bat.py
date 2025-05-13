import pygame

#Taille de la chauve-souris
bat_size = 20


class Bat(pygame.sprite.Sprite):

    def __init__(self, jeu):
        super().__init__()
        self.jeu = jeu
        self.image = pygame.image.load('bat.png')
        self.rect = self.image.get_rect()
        self.velocity = 5
        self.size = bat_size
        self.rect.center = (610, 620)

    #Fonction pour faire monter la chauve souris
    def up(self):
        self.rect.y = self.rect.y - self.velocity

    # Fonction pour faire descendre la chauve souris
    def down(self):
        self.rect.y = self.rect.y + self.velocity

    #Focntion pour faire faire des allés-retour à la chauve-souris
    def round_trip(self):

        if self.rect.center[1] >= 0 - self.size:
            self.up()
        if self.rect.center[1] == 0 - self.size:
            self.rect.y = 600
            self.down()
