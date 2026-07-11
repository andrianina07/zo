#!/usr/bin/env python

""" for x in range (0, 11):
    print(f"Table de {x} :")
    for y in range (0,11):
        print(f"{x} * {y} =={x * y}")
print() """



x = 0
while(x <= 11):
    print(f"Table de {x} : ", end= " ")
    
    y = 0
    while(y <= 11):
        print(f"{x * y}", end= " ")
        y += 1
        
    print()
    x += 1