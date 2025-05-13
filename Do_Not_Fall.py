import pygame
from jeu import Jeu
from Plateau import*
from graphics import*
from player import*
from bat import*

pygame.init()
#Taille de la fenêtre
screen = pygame.display.set_mode((1080, 720))
#Nom de la fenêtre
pygame.display.set_caption("Do Not Fall")
#Affiche le fond du menu
fond = pygame.image.load("MENU1.jpg").convert()
#Affichage du fond
screen.blit(fond, (0, 0))

pygame.display.flip()
#Affiche le fond du plateau
background = pygame.image.load('cave.jpg')

jeu = Jeu()

#Fonction du menu
def Menu():
    trous=randint(1,4)
    win = False
    game_over = False
    running = True
    while 1:
        p1 = wait_clic()
        #Cadre imaginaire pour lancer le jeu
        if 418 < p1[0] < 700 and 490 < p1[1] < 580:
            if running == False:
                running = True
            #Tant que le jeu est en cours :
            while running:
                if win is False and game_over is False:
                    #afficher le fond (les maps)
                    screen.blit(background, (0, 0))
                    #afficher les blocs
                    afficher_plateau(trous, screen)
                    #afficher le joueur
                    screen.blit(jeu.player.image, jeu.player.rect)

                    #afficher le chauve-souris et lui faire faire des allés-retour
                    for bat in jeu.all_bat:
                        bat.round_trip()

                    # afficher la chauve-souris
                    jeu.all_bat.draw(screen)
                    pygame.display.flip()

                    # Fermeture du jeu
                    for event in pygame.event.get():
                        if event.type == pygame.QUIT:
                            running = False
                            pygame.quit()
                            print("Fin du jeu")

                        elif event.type == pygame.KEYDOWN:
                            # Le personnage peut se déplacer vers la droite seulement si son x est < 720
                            if event.key == pygame.K_RIGHT and jeu.player.rect.x < 720:
                                jeu.player.move_right()
                            # Le personnage peut se déplacer vers la gauche seulement si son x est > 290
                            elif event.key == pygame.K_LEFT and jeu.player.rect.x > 290:
                                jeu.player.move_left()
                            # Le personnage peut se déplacer vers le bas seulement si son y est < 500
                            elif event.key == pygame.K_DOWN and jeu.player.rect.y < 500:
                                jeu.player.move_down()
                            # Le personnage peut se déplacer vers le haut seulement si son y est > 70
                            elif event.key == pygame.K_UP and jeu.player.rect.y > 70:
                                jeu.player.move_up()

                    # Victoire si le joueur est dans les coordonnées de la case du coffre
                    if jeu.player.rect.center == (770, 610):
                        win = True
                    # Défaite si le joueur rentre en contacta avec la chauve souris
                    if jeu.bat.rect.center == jeu.player.rect.center:
                        game_over = True

                    # Si la map 1 est choisi
                    if trous == 1:
                        # Défaite si le joueur est dans les coordonnées d'une des cases troues
                        if jeu.player.rect.center == (770, 130) or jeu.player.rect.center == (290, 290) \
                        or jeu.player.rect.center == (450, 290) or jeu.player.rect.center == (290, 450) \
                        or jeu.player.rect.center == (450, 610) or jeu.player.rect.center == (770, 450):
                            game_over = True
                    # Si la map 2 est choisi
                    if trous == 2:
                        # Défaite si le joueur est dans les coordonnées d'une des cases troues
                        if jeu.player.rect.center == (610, 130) or jeu.player.rect.center == (770, 290) \
                        or jeu.player.rect.center == (450, 290) or jeu.player.rect.center == (770, 290) \
                        or jeu.player.rect.center == (610, 610):
                            game_over = True
                    # Si la map 3 est choisi
                    if trous == 3:
                        # Défaite si le joueur est dans les coordonnées d'une des cases troues
                        if jeu.player.rect.center == (450, 130) or jeu.player.rect.center == (770, 130) \
                        or jeu.player.rect.center == (450, 450) or jeu.player.rect.center == (610, 450) \
                        or jeu.player.rect.center == (610, 610):
                            game_over = True
                    # Si la map 4 est choisi
                    if trous == 4:
                        # Défaite si le joueur est dans les coordonnées d'une des cases troues
                        if jeu.player.rect.center == (770, 130) or jeu.player.rect.center == (450, 290) \
                        or jeu.player.rect.center == (770, 290) or jeu.player.rect.center == (290, 450) \
                        or jeu.player.rect.center == (610, 610):
                            game_over = True


                elif game_over is True:
                    GAME_OVER = pygame.image.load("GAME_OVER.jpg").convert()
                    screen.blit(GAME_OVER, (0, 0))
                    pygame.display.flip()
                    # Attente d'un clic pour revenir au menu
                    p2 = wait_clic()
                    if 0 < p2[0] < 1080 and 0 < p2[1] < 720:
                        screen.blit(pygame.image.load("MENU1.jpg").convert(), (0, 0))
                        jeu.player.rect.center = (290, 130)
                        game_over = False
                        running = False
                elif win is True:
                    WIN = pygame.image.load("WIN.jpg").convert()
                    screen.blit(WIN, (0, 0))
                    pygame.display.flip()
                    # Attente d'un clic pour revenir ua menu
                    p2 = wait_clic()
                    if 0 < p2[0] < 1080 and 0 < p2[1] < 720:
                        screen.blit(pygame.image.load("MENU1.jpg").convert(), (0, 0))
                        jeu.player.rect.center = (290, 130)
                        trous = randint(1,4)
                        win = False
                        running = False
                pygame.display.flip()


        # Cadre imaginaire pour aller au tutoriel
        elif 477 < p1[0] < 631 and 604 < p1[1] < 687:
            fond = pygame.image.load("comment_jouer1.jpg").convert()
            f = pygame.display.set_mode((1080, 720))
            f.blit(fond, (0, 0))
            pygame.display.flip()
        # Cadre imaginaire pour revenir au menu
        if 41 < p1[0] < 110 and 53 < p1[1] < 115:
            f = pygame.display.set_mode((1080, 720))
            fond = pygame.image.load("MENU1.jpg").convert()
            f.blit(fond, (0, 0))
            pygame.display.flip()
        pygame.display.flip()

Menu()

