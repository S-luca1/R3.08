def grand(a : float , b: float):
    if a > b :
        return a
    else :
        return b


def seuil(a : float , b : float = 10):
    if a >= b :
        return print("seuil atteint")
    else :
        return print("seuil non atteint")


def grand2(*args):
    a = args[0]
    for b in args:
        if b > a:
            a = b
    return a


def seuil2(a : float = 3 , *args):
    b = 0
    for c in args:
        if c <= a:
            b += 1
        return b

def dico(*args, **kwargs):

    for a in kwargs:
        return args, a

class Tasse:
    matiere : str = "céramique"
    def __init__(self, couleur, contenance, marque):
        self.couleur : str = couleur
        self.contenance : float = contenance
        self.marque : str = marque

    def __str__(self):
        return f'la tasse de matière {Tasse.matiere}, de couleur {self.couleur} et de marque {self.marque} a une contenance de {self.contenance} ml.'

    def ajout(self, contenu):
        self.contenu = contenu

