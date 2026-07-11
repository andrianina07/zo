#!/usr/bin/env python

import sys

""" texte2 = 0

if len(sys.argv) != 2:
    print("none")
elif texte2 == 0:

    texte1 = sys.argv[1]

# parcourir chaque caractere
    for txt in texte1:
        if txt == 'z':
         print('z',end='')
         texte2 += 1
# si on n'a pas de z
elif texte2 == 0:
   print("none") """



count = 0

if len(sys.argv) > 1:
    text1 = sys.argv[1]
    for txt in text1:
        if txt == 'z':
            print('z', end='')
            count += 1

if len(sys.argv) != 2 or count == 0:
   print("none")