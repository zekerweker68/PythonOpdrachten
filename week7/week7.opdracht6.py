try:
    getal = int(input("Geef een getal: "))
    print(100 / getal)
except ValueError:
    print("Dat is geen geldig getal.")
except ZeroDivisionError:
    print("Je kunt niet door nul delen.")