import pygame


class Player(pygame.sprite.Sprite):

    def __init__(self, jeu):
        super().__init__()
        self.jeu = jeu
        self.velocity = 5
        self.image = pygame.image.load('man.png')
        self.rect = self.image.get_rect()
        self.rect.center = (290,130)

    #Déplacement vers la droite du personnage
    def move_right(self):
        if not self.jeu.collision(self, self.jeu.all_bat):
            self.rect.x = self.rect.x + 160



    # Déplacement vers la gauche du personnage
    def move_left(self):
        if not self.jeu.collision(self, self.jeu.all_bat):
            self.rect.x = self.rect.x - 160



    # Déplacement vers le haut du personnage
    def move_up(self):
        if not self.jeu.collision(self, self.jeu.all_bat):
            self.rect.y = self.rect.y - 160



    # Déplacement vers le bas du personnage
    def move_down(self):
        if not self.jeu.collision(self, self.jeu.all_bat):
            self.rect.y = self.rect.y + 160




