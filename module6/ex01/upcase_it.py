#!/usr/bin/env python

#verification le nombre de parametre
import sys 
if len(sys.argv) != 2:
    print("none")
else:
    #convertie en majuscule
    print(sys.argv[1].upper())