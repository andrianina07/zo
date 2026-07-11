#!/usr/bin/python

number = input("Give me a number: ")

try:
    number1 = int(number) 
    print(number1)
except:
    number2 = float(number)
    number_round = round(number2)
    print(number_round +1)