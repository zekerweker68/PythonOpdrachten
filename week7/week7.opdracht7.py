try:
    resultaat = 10 / 2
    print(resultaat)
except ZeroDivisionError:
    print("Kan niet delen door 0.")
finally:
    print("Klaar met rekenen.")