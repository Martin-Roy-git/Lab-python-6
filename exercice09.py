# Exercice 9 : trouver le mot le plus long d'une phrase
phrase = input("Entrez une phrase : ")

mot_le_plus_long = ""
for mot in phrase.split():
    mot = mot.strip(".,;:!?\"()")  # retire la ponctuation aux extrémités
    if len(mot) > len(mot_le_plus_long):
        mot_le_plus_long = mot

print(f"Mot le plus long : {mot_le_plus_long}")
