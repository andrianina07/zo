#!/usr/bin/env python

import sys

if len(sys.argv) != 3:
    print("none")
else:
    try:
        # value les erreur
        start = int(sys.argv[1])
        end = int(sys.argv[2])

        if start >= end:
            print("none")
            # creation de liste affiche 
        else:
             number = list(range(start , end + 1))
             print(number)

             # si ce ne sont des nombres
    except:
        print("none")


