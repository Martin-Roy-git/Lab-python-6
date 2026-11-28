# Exercice 11 : masquer un numéro de carte avec validations
saisie = input("Entrez votre numéro de carte de crédit : ")

# Supprimer les espaces et les tirets
numero = saisie.replace(" ", "").replace("-", "")

if not numero.isdigit():
    print("Erreur : le numéro doit contenir uniquement des chiffres.")
elif len(numero) < 16:
    print(f"Erreur : le numéro contient {len(numero)} chiffres, il en faut 16 (trop court).")
elif len(numero) > 16:
    print(f"Erreur : le numéro contient {len(numero)} chiffres, il en faut 16 (trop long).")
else:
    masque = "*" * 12 + numero[-4:]
    print(f"Numéro masqué : {masque}")
