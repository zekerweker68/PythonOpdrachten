while True:
    try:
        getal = int(input("Geef een getal tussen 1 en 10: "))

        if getal <= 10 and getal != 0:
         break

        else:
            print("dat is geen getal tussen 1 en 10 >:(")

    except ValueError:
        print("Dat is geen getal, voer een getal in")