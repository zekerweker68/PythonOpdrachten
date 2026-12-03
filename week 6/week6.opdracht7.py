class Klant:
    def __init__(self, naam, telefoonnummer):
        self.naam = naam
        self.telefoonnummer = telefoonnummer
    def __str__(self):
        print(f"{self.naam} {self.telefoonnummer}")
klant1 = Klant("Jan", 310633983411)
klant2 = Klant("Peter", 310639837121)
klant3 = Klant("Thomas", 310698273461)
klant4 = Klant("Zekeriya", 310639485721)
klant5 = Klant("Kees", 310621938211)

for Klant in [klant1, klant2, klant3, klant4, klant5]:
  Klant.__str__()