#!/usr/bin/env python

import sys 

def shrink(texte):
    print(texte[:8])

def elarge(texte):
    while len(texte) < 8:
        texte += "Z"
        print(texte)

if len(sys.argv) ==1:
    print("none")
else:
    for arg in sys.argv[1:]:
        if len(arg) > 8:
            shrink(arg)
        elif len(arg) < 8:
            elarge(arg)
        else:
            print(arg)