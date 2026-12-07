class Persoon:
    def __init__(self, naam, leeftijd, lengte):
        self.naam = naam
        self.leeftijd = leeftijd
        self.lengte = lengte

    def info(self):
        print(f"Naam: {self.naam} \t Leeftijd: {self.leeftijd} \t lengte: {self.lengte}")

    def begroet(self):
        print(f"Hoi ik ben {self.naam}!")
        print(f"Hoi ik ben {self.leeftijd} jaar oud!")
        print(f"Hoi ik ben {self.lengte}m lang!")


nm = Persoon("Daniël", "21", "1.67")
nm.info()

bg = Persoon("Daniël", "21", "1.67")
bg.begroet()