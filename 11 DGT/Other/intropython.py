'''
    name: Michael Kirkland
    date: 1/07/24
    version: 1
    description: basic python knowledge
'''

#------libraries------
import random
import string
import time

#------functions------



#------main routine------
name = {'Michael': 15, 'Jim': 13, 'Bob': 15, 'Mr. Twaites': 4837}
i = 1
x = 1

while i<9:
    print(f"Hello, {name[0]} clone #{i}. You are {name[0]} years old.")
    i += 1

while x<4:
    print(f'Hello, {name[x]}.')
    x += 1

