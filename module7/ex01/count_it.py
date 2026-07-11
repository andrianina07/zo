#!/usr/bin/env python

import sys

texte = sys.argv[1:]  

if len(texte) == 0:
    print("none")
else:
    print("parameters: ",len(texte))

    #obligatoire boucle for
    for txt in texte:
        print(txt + ":" ,len(txt))