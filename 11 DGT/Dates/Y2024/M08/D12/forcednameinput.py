#------------------------------------------------
# Name: Forced name input - validating
# Purpose: To validate and force correct input
# Author: Michael Kirkland
# Created: 12/08/2024
#------------------------------------------------
import random
import string

#----functions-----
def force_name():
    while True:
        text=str(input("Your name: "))
        if len(text)>= 2 and len(text)<= 10 and text.isalpha():
            print(text)
            break
        else:
            print("ERROR")

#---main routine---

#user input for name

force_name()
