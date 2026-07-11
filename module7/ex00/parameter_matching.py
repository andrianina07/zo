#!/usr/bin/env python

import sys
if len(sys.argv) != 2:
    print("none")
else:
    txt = sys.argv[1]

    user_input =input("What was the parameter? ") # demander a l'utulisateur

    if user_input == txt:
        print("Good job!")
    else:
        print("Nope sorry......")
