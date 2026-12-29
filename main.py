while True:
    saisie = input("Grammes (q pour quitter) : ")
    if saisie == "q":
        break
    grammes = float(saisie)
    kg = grammes / 1000
    print(grammes, "g =", kg, "kg")