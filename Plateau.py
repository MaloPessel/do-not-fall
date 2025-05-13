from graphics import *
from pygame import *
from Graphe import *
from random import*
#création du graphe
g = Graphe()
#creation des sommets du graphe
sommets = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p']
#coordonnées des sommets du graphe
coord_sommets = {"a": (210, 51), "b": (370, 51), "c": (530, 51), "d": (690, 51), "e": (210, 212), "f": (370, 212),
                 "g": (530, 212), "h": (690, 212), "i": (210, 373), "j": (370, 373), "k": (530, 373), "l": (690, 373),
                 "m": (210, 534), "n": (370, 534), "o": (530, 534), "p": (690, 534)}

for nom in sommets:
    g.ajouter_sommet(nom)
#Création des arètes entre les sommets
aretes = [('a', 'b'), ('a', 'e'), ('b', 'c'), ('b', 'f'), ('c', 'd'), ('c', 'g'), ('d', 'h'), ('e', 'f'), ('e', 'i'),
          ('f', 'j'), ('f', 'g'), ('g', 'h'), ('g', 'k'), ('h', 'l'), ('i', 'm'), ('i', 'j'), ('j', 'n'), ('j', 'k'),
          ('k', 'o'), ('k', 'l'), ('l', 'p'), ('m', 'n'), ('n', 'o'), ('o', 'p')]
for couple in aretes:
    g.ajouter_arete(couple)
#définition des différentes images du plateau
rock = pygame.image.load('rock.png')
rock_win = pygame.image.load('rock_win.png')
rock_hole = pygame.image.load('rock_hole.png')

#plateau1
cases_vides1 = ["a","b","c","g","h","j","k","m","o"]
trous1 =["d","e","f","i","n","l"]
trésor = "p"

#plateau2
cases_vides2 =["a","b","e","g","i","j","k","l","m","n"]
trous2 =["c","d","f","h","o"]
trésor = "p"

#plateau3
cases_vides3 =["a","c","e","f","g","h","i","l","m","n"]
trous3=["b","d","j","k","o"]
trésor = "p"

#plateau4
cases_vides4 =["a","b","c","e","g","j","k","l","m","n"]
trous4=["d","f","h","i","o"]
trésor = "p"

cases_trous =[]
#affichage aléatoire d'un plateau
def afficher_plateau(trous, screen):
    if trous ==1:
        cases_trous = trous1
        cases_vides = cases_vides1
    elif trous == 2:
        cases_trous = trous2
        cases_vides = cases_vides2
    elif trous == 3:
        cases_trous = trous3
        cases_vides = cases_vides3
    elif trous == 4:
        cases_trous = trous4
        cases_vides = cases_vides4

    for s in cases_vides:
        screen.blit(rock, coord_sommets[s])
    for s in sommets[15]:
        screen.blit(rock_win, coord_sommets[s])
    for s in cases_trous:
        screen.blit(rock_hole,coord_sommets[s])

