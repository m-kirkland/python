#------------------------------------------------#
# name: Heads or Tails                           #
# purpose: A heads/tails quiz                    #
# date: 20/08/24                                 #
# author: Michael Kirkland                       #
#------------------------------------------------#

#--------libraries--------
import random

#--------functions--------
def intro(name):
    spaces = ' ' * (14 - len(name))
    print(f'''
 __| |____________________________________________| |__
(__   ____________________________________________   __)
   | |                                            | |
   | |{spaces}Welcome, {name}!{spaces}| |
   | |                                            | |
   | |     Guess the coin flip 3 times before     | |
   | |                the computer.               | |
   | |                                            | |
 __| |____________________________________________| |__
(__   ____________________________________________   __)
   | |                                            | |
''')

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
    while True:
        try:
            guess = str(input(f'Q{question}. Your guess [H, T]: '))
            if guess == 'h' or guess == 't' or guess == 'H' or guess == 'T':
                return guess
            else:
                print('\nAn error occured, retry.\n')
                pass
        except:
            print('\nAn error occured, retry.\n')
            pass

def quiz():
    user_score = 0
    comp_score = 0
    i = 0
    while user_score != 3 and comp_score != 3:
        i += 1
        comp_choice = coin_flip(options)
        user_choice = ask_user(i)
        if comp_choice == user_choice:
            user_score += 1
        elif comp_choice != user_choice:
            comp_score += 1
        print(f'\n{user_score}:{comp_score}\n')
    if user_score == 3:
        print(f'\n{user_score}:{comp_score} | You won!\n')
    elif comp_score == 3:
        print(f'\n{user_score}:{comp_score} | You lost!\n')

#----------main-----------
options = ['H', 'T']
print('\nBest 2 Three\n\n')
user_name = get_name()
user_age = get_age()
intro(user_name)
quiz()
