class Personnage:

    def personnage(self, pseudo : str):

        self.pseudo = pseudo
        self.niveau = 1
        self.pv = 1
        self.initiative = 1

    def __init__(self, pseudo : str, niveau : float):

        self.pseudo = pseudo
        self.niveau = niveau
        self.pv = niveau
        self.initiative = niveau
        self.degat = niveau

    def attaque(self, second_personnage):

        if self.initiative > second_personnage.initiative:
            second_personnage.pv -= self.degat

            if second_personnage.pv <= 0:
                print(second_personnage.pseudo, "est mort")

            else:
                self.pv -= second_personnage.degat

                if self.pv <= 0:
                    print(self.pseudo, "est mort")

        elif self.initiative < second_personnage.initiative:
            self.pv -= second_personnage.degat

            if self.pv <= 0:
                print(self.pseudo, "est mort")

            else:
                second_personnage.pv -= self.degat

                if second_personnage.pv <= 0:
                    print(second_personnage.pseudo, "est mort")

        else:
            self.pv -= second_personnage.degat
            second_personnage.pv -= self.degat

            if self.pv <= 0:
                print(self.pseudo, "est mort")

            if second_personnage.pv <= 0:
                print(second_personnage.pseudo, "est mort")

    def combat(self, second_personnage):

        while self.pv > 0 and second_personnage.pv >0 :

            if self.initiative > second_personnage.initiative:
                second_personnage.pv -= self.degat
                print(self.pseudo, "attaque !", second_personnage.pseudo, "prend", self.degat, "de dégâts.", second_personnage.pv, "pv restant.")

                if second_personnage.pv <= 0:
                    print(second_personnage.pseudo, "est mort")

                else:
                    self.pv -= second_personnage.degat
                    print(second_personnage.pseudo, "attaque !", self.pseudo, "prend", second_personnage.degat, "de dégâts.", self.pv, "pv restant.")

                    if self.pv <= 0:
                        print(self.pseudo, "est mort")


            elif self.initiative < second_personnage.initiative:
                self.pv -= second_personnage.degat
                print(self.pseudo, "attaque !", second_personnage.pseudo, "prend", self.degat, "de dégâts.", second_personnage.pv, "pv restant.")

                if self.pv <= 0:
                    print(self.pseudo, "est mort")

                else:
                    second_personnage.pv -= self.degat
                    print(self.pseudo, "attaque !", second_personnage.pseudo, "prend", self.degat, "de dégâts.", second_personnage.pv, "pv restant.")

                    if second_personnage.pv <= 0:
                        print(second_personnage.pseudo, "est mort")

            else:
                self.pv -= second_personnage.degat
                print(self.pseudo, "attaque !", second_personnage.pseudo, "prend", self.degat, "de dégâts.", second_personnage.pv, "pv restant.")
                second_personnage.pv -= self.degat
                print(self.pseudo, "attaque !", second_personnage.pseudo, "prend", self.degat, "de dégâts.", second_personnage.pv, "pv restant.")

                if self.pv <= 0:
                    print(self.pseudo, "est mort")

                if second_personnage.pv <= 0:
                    print(second_personnage.pseudo, "est mort")

    def soigner(self):

        if self.pv < self.niveau:
            self.pv = self.niveau

    def __str__(self):
        return f"{self.pseudo} (Niv {self.niveau}) - PV: {self.pv}, Init: {self.initiative}"


class Guerrier(Personnage):

    def __init__(self, pseudo : str, niveau : int = 1):

        super().__init__(pseudo, niveau)

        self.pv = niveau * 8 + 4
        self.initiative = niveau * 4 + 6
        self.degat = niveau * 2


class Mage(Personnage):

    def __init__(self, pseudo : str, niveau : int = 1):

        super().__init__(pseudo, niveau)

        self.pv = niveau * 5 + 10
        self.initiative = niveau * 6 + 4
        self.mana = niveau * 5

        if self.mana < 4:
            self.degat = niveau + 3
            self.mana -= 4

        else:
            self.degat = niveau




p1 = Guerrier("Guerrier1", 3)
p2 = Mage("Mage1", 3)

print(p1)
print(p2)

p1.combat(p2)