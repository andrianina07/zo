#!/usr/bin/env python

def greeting (name = "noble stranger"):
    if not isinstance(name,str):
        print("Error! It was not name")
    else:
        print("Hello ," + name + ".")

greeting('Alexandra')
greeting('Wil')
greeting()
greeting(42)