# Exercice 10 : masquer un numéro de carte de crédit
numero = input("Entrez votre numéro de carte de crédit : ")

if len(numero) > 4:
    masque = "*" * (len(numero) - 4) + numero[-4:]
else:
    masque = numero

print(f"Numéro masqué : {masque}")
