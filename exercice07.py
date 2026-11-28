# Exercice 7 : valider (sommairement) une adresse courriel
courriel = input("Entrez une adresse courriel : ")

position_arobase = courriel.find("@")

if position_arobase == -1:
    print("L'adresse semble invalide : il manque le caractère @.")
elif "." not in courriel[position_arobase + 1:]:
    print("L'adresse semble invalide : il manque un point après le @.")
else:
    print("L'adresse semble valide.")
