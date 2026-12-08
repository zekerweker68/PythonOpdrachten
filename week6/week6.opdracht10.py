class Klant:

    def __init__(self, telefoonnummer):
        self.telefoonnummer = telefoonnummer


klant = Klant(input("Typ de telefoonnummer:"))

if not len(klant.telefoonnummer) >= 10:
    print("Telefoonnummer is niet meer dan 10 cijfers, klopt niet!")


