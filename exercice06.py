# Exercice 6 : valider un nom d'utilisateur
nom = input("Entrez un nom d'utilisateur : ")

if nom.isalnum() and len(nom) >= 5:
    print("Nom d'utilisateur valide.")
else:
    print("Nom d'utilisateur invalide.")
    if not nom.isalnum():
        print("- Il doit contenir uniquement des lettres et des chiffres.")
    if len(nom) < 5:
        print("- Il doit contenir au moins 5 caractères.")
