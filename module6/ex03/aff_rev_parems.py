#!/usr/bin/env python

import sys
if len(sys.argv) == 1:
    print("none")
else:
#recupere les parametre sans nom
    params = sys.argv [1:]
    for param in reversed(params):  # on les affiche en ordre inverse

        print(param)
