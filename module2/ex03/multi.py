#!/usr/bin/env python

x = int(input("Enter the first number:"))
y =int(input("Enter the seconde number:"))

 #calcul

resultat = x * y 
print(f"{x} *{y} = {resultat}")

    # verification

if resultat > 0:
        print("the resultat is positive")
elif resultat < 0:
        print("the resultat is negative")
else:
        print("the resultat is positive and negative")
