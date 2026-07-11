#!/usr/bin/env python

import sys
import re
if len(sys.argv) != 3:
    print("none")
else:
   text1 = sys.argv [1]
   text2 = sys.argv[2]
   txt = re.findall(text1,text2) #cite le mot dans la variable

   if len(txt) == 0:
       print("none")
   else:
       print(len(txt)) # taille le txt no print