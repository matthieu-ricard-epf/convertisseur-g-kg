while True:
    saisie = input("Grammes (q pour quitter) : ")
    if saisie == "q":
        break
    try:
        grammes = float(saisie.replace(",", "."))
    except ValueError:
        print("Entre un nombre valide.")
        continue
    kg = grammes / 1000
    print(grammes, "g =", kg, "kg")