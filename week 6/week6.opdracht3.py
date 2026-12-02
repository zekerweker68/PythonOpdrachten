class Persoon:
    def __init__(self, naam, leeftijd):
        self.naam = naam
        self.leeftijd = leeftijd
    def begroet(self):
        print(f"Hoi mijn naam is {self.naam} en ik ben {self.leeftijd} jaar oud")
persoon1 = Persoon("Jan", 16)
persoon1.begroet()