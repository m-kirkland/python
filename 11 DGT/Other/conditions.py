'''
    author: Michael Kirkland
    date: 02/07/24
    version: 1
    description: conditions
'''

import random
import string

#-------functions---------

def formal_name(name_input):
    name = name_input[0].upper() + name_input[1:len(name_input)]
    return name

def intro(name):
    print(f'Hi, {name}!')

#-----main routine--------
    
while True:
    try:
        name_input = input('Your name: ')
        intro(formal_name(name_input))
        
    except:
        print('The name you entered triggered an error.')

