#!/usr/bin/env python

import sys

def downcase_all (text):
    return text.lower()

if len(sys.argv) == 1:
    print("none")
else:
    for arg in sys.argv[1:]:
        print(downcase_all(arg))