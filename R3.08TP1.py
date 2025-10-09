import math

class Point:
    def __init__(self, a: float = 0.0, b: float = 0.0):
        self.x = a
        self.y = b

    def distanceCoord(self, a: float, b: float) -> float:
        return math.sqrt((self.x - a) ** 2 + (self.y - b) ** 2)

    def distancePoint(self, camarade: 'Point') -> float:
        return math.sqrt((self.x - camarade.x) ** 2 + (self.y - camarade.y) ** 2)

class Cercle:
    def __init__(self, rayon: float, centre: float =None):
        if centre is None:
            self.centre = Point(0, 0)
        else:
            self.centre = centre
        self.rayon = rayon

    def diametre(self) -> float:
        return 2 * self.rayon

    def perimetre(self) -> float:
        return 2 * math.pi * self.rayon

    def surface(self) -> float:
        return math.pi * self.rayon ** 2

    def est_en_intersection(self, autre_cercle):
        distance_centres = self.centre.distance(autre_cercle.centre)
        return distance_centres <= (self.rayon + autre_cercle.rayon)

    def contient_point(self, point):
        return self.centre.distance(point) <= self.rayon

class Rectangle:
    def __init__(self, *args):
        if len(args) == 0:
            self.point_bg = Point(0, 0)
            self.longueur = 1
            self.hauteur = 1
        elif len(args) == 3 and isinstance(args[0], Point):
            self.point_bg = args[0]
            self.longueur = args[1]
            self.hauteur = args[2]
        elif len(args) == 2 and isinstance(args[0], Point) and isinstance(args[1], Point):
            p1, p2 = args
            self.point_bg = Point(min(p1.x, p2.x), min(p1.y, p2.y))
            self.longueur = abs(p2.x - p1.x)
            self.hauteur = abs(p2.y - p1.y)
        else:
            raise ValueError("Paramètres incorrects pour le constructeur.")

    def surface(self) -> float:
        return self.longueur * self.hauteur

    def perimetre(self) -> float:
        return 2 * (self.longueur + self.hauteur)

    def point_bas_gauche(self):
        return self.point_bg

    def point_bas_droit(self):
        return Point(self.point_bg.x + self.longueur, self.point_bg.y)

    def point_haut_gauche(self):
        return Point(self.point_bg.x, self.point_bg.y + self.hauteur)

    def point_haut_droit(self):
        return Point(self.point_bg.x + self.longueur, self.point_bg.y + self.hauteur)

    def contient_point(self, p: Point):
        return (self.point_bg.x <= p.x <= self.point_bg.x + self.longueur and
                self.point_bg.y <= p.y <= self.point_bg.y + self.hauteur)

    def aire(self, cote1: float = 0.0 ,cote2: float = 0.0):
        return cote1 * cote2 / 2