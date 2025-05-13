class Arete:
    def __init__(self, couple_sommets, valeur=None):
        self.couple = couple_sommets
        self.valeur = valeur

class Sommet:
    def __init__(self, nom, valeur=None):
        self.nom = nom
        self.aretes = []
        self.valeur = valeur

    def lister_successeurs(self):
        L = []
        for a in self.aretes:
            L.append(a.couple[1])
        return L

class Graphe:
    def __init__(self):
        self.sommets = []

    def ajouter_sommet(self, nom, valeur=None):
        s = Sommet(nom, valeur)
        self.sommets.append(s)

    def ajouter_arete(self, couple_noms, valeur=None):
        for x in self.sommets:
            if x.nom == couple_noms[0]:
                s1 = x
            elif x.nom == couple_noms[1]:
                s2 = x
        a1 = Arete((s1,s2), valeur)
        a2 = Arete((s2,s1), valeur)
        s1.aretes.append(a1)
        s2.aretes.append(a2)

    def parcours_profondeur(self, nom_sommet, vus=[]):
        for s in self.sommets:
            if s.nom == nom_sommet:
                sbed = s
                break
        vus = vus + [sbed.nom]
        for s in sbed.lister_successeurs():
            if s.nom not in vus:
                vus = self.parcours_profondeur(s.nom, vus)
        return vus






