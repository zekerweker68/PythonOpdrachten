class Persoon:
    def __init__(self, naam, leeftijd):
        self.naam = naam
        self.leeftijd = leeftijd
    def toon_info(self):
        print(f"{self.naam} {self.leeftijd}")
persoon1 = Persoon("Jan", 16)
persoon1.toon_info()