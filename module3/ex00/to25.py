#!/usr/bin/env python

# demander

number = int(input("Enter a number less than 25: "))

if number > 25:
        print("Error")
else: 
    #boucle

    while number <= 25:
            print("Inside the loop,my variable is ", number)
            number = number + 1