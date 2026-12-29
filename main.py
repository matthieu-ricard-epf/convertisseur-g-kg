while True:
    saisie = input("Grammes (q pour quitter) : ")
    if saisie == "q":
        break
    try:
        grammes = float(saisie.replace(",", "."))
    except ValueError:
        print("Entre un nombre valide.")
        continue
    if grammes < 0:
        print("Une masse ne peut pas etre negative.")
        continue
    kg = grammes / 1000
    print(grammes, "g =", kg, "kg")