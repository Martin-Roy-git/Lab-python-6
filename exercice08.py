# Exercice 8 : compter lettres, chiffres et espaces
texte = input("Entrez une chaîne de caractères : ")

lettres = 0
chiffres = 0
espaces = 0

for caractere in texte:
    if caractere.isalpha():
        lettres += 1
    elif caractere.isdigit():
        chiffres += 1
    elif caractere == " ":
        espaces += 1

print(f"Lettres : {lettres}")
print(f"Chiffres : {chiffres}")
print(f"Espaces : {espaces}")
