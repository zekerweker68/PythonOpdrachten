class Huisdier:

  def __init__(self, naam):
    self.naam = naam

  def begroet(self):
    print(f"Hoi! Ik ben {self.naam}.")


mijn_kat = Huisdier("Mia")
mijn_kat.begroet()