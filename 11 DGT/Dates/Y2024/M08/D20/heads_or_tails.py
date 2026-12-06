#------------------------------------------------#
# name: Heads or Tails                           #
# purpose: A heads/tails quiz                    #
# date: 20/08/24                                 #
# author: Michael Kirkland                       #
#------------------------------------------------#

#--------libraries--------
import random

#--------functions--------
def intro():
    print('\nGuess the right coin flip 5 times:\n')

def get_name():
    name = ''
    while not name.isalpha() or name == '':
        name = input('Your name [Firstname]: ')
        if not name.isalpha() or name == '':
            print('\nAn error occured. Try again.\n')
    return name

def get_age():
    while True:
        try:
            age = int(input('Your age [years]: '))
            return age
        except:
            print('\nAn error occured. Try again.\n')
            pass
        

def coin_flip(options):
    result = options[random.randint(0, 1)]
    return result

def ask_user(question):
    try:
        guess = str(input(f'Q{question}. Your guess [H, T]: '))
        return guess
    except:
        print('An error occured, retry.')

def quiz():
    correct = 0
    for i in range(1, 6):
        comp_choice = coin_flip(options)
        user_choice = ask_user(i)
        if comp_choice == user_choice:
            correct += 1
    print(f'\nYou got {correct} correct.')

#----------main-----------
options = ['H', 'T']

intro()
user_name = get_name()
user_age = get_age()
quiz()
