class Klant:
    def __init__(self, naam, telefoonnummer):
        self.naam = naam
        self.telefoonnummer = telefoonnummer
    def toon_info(self):
        print(f"{self.naam} {self.telefoonnummer}")
klant1 = Klant("Jan", 310633983411)
klant2 = Klant("Peter", 310639837121)
klant3 = Klant("Thomas", 310698273461)
klant4 = Klant("Abdul", 310639485721)
klant5 = Klant("Zekeriya", 310621938211)
klant1.toon_info()
klant2.toon_info()
klant3.toon_info()
klant4.toon_info()
klant5.toon_info()
