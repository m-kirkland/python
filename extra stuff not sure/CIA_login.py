'''
    author: Michael Kirkland
    date: 13/06/24
    version: 1
    description: FBI login system...
'''

#-------library
import random
import sys

#-------fuctions
def intro():
    print('''
***********************************
*        Welcome to the CIA       *
***********************************
''')

def validate():
    attempts = 3
    user = 'billybob'
    password = 'pumpkin'
    if(user_guess == user and pass_guess == password):
        print("ACCESS ACCEPTED")
    else:
        attempts -= 1
        if attempts == 0:
            print("ACCESS DENIED")
        else:
            print(f"Your username or password is incorrect.\n\nYou have {attempts} attempts left.")
            ask_user()

def ask_user():
    global user_guess
    global pass_guess
    user_guess = input('Username:')
    pass_guess = input('Password:')
    validate()

#-------main routine

#intro
intro()

#validate user
ask_user()
