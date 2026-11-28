# Exercice 12 : vérifier la robustesse d'un mot de passe
import string

mot_de_passe = input("Entrez un mot de passe : ")

criteres = {
    "Au moins 8 caractères": len(mot_de_passe) >= 8,
    "Une lettre majuscule": any(c.isupper() for c in mot_de_passe),
    "Une lettre minuscule": any(c.islower() for c in mot_de_passe),
    "Un chiffre": any(c.isdigit() for c in mot_de_passe),
    "Un caractère spécial": any(c in string.punctuation for c in mot_de_passe),
}

print("\nCritères respectés :")
for critere, respecte in criteres.items():
    if respecte:
        print(f"  ✔ {critere}")

print("\nCritères non respectés :")
manquants = [c for c, ok in criteres.items() if not ok]
if manquants:
    for critere in manquants:
        print(f"  ✘ {critere}")
else:
    print("  Aucun : mot de passe valide !")
