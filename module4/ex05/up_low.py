#!/usr/bin/python

text = input("Enter a string: ")

resultat = ""

for lettre in text :
    if lettre.islower():
        resultat += lettre.upper()
    elif lettre.isupper():
        resultat += lettre.lower()
    else:
        resultat += lettre

print(resultat)