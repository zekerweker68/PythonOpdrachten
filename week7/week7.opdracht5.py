while True:
    try:
        getal = int(input("Geef een getal: "))
        break
    except ValueError:
        print("Dat is geen getal, voer een getal in")

