#!/bin/bash
# Fait un commit par exercice (à lancer dans Lab_06 après git init).
for i in 01 02 03 04 05 06 07 08 09 10 11 12; do
  git add exercice$i.py
  git commit -m "Ajout de l'exercice $i"
done
