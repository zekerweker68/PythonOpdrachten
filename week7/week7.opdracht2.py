try:
  getal1 = int(input("Geef een getal: "))
  getal2 = int(input("Geef een tweede getal: "))
  print(getal1 / getal2)
except ZeroDivisionError:
  print("Kan geen 0 gebruiken voor delen.")
#yo