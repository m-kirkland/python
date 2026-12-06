#------------------------------------------------------------------
# name: Rock, Paper, Scissors.
# purpose: A game to play rock, paper, scissors with the computer.
# author: Michael Kirkland
# date: 23/08/2024
#------------------------------------------------------------------

#-------libaries-------

import random
import time

#-------functions-------

def intro(name):
    print(f'''
                Welcome, {name}!

    This is rock, paper, scissors. If you beat
    the computer best to three, you win!

                  you:computer

''')

def force_username():
    username = ''
    while username == '' or ' ' in username or not username.isalpha():
        username = input("Your name [Firstname]: ")
        if username == '' or ' ' in username or not username.isalpha():
            print('\nAn error occured. Make sure your firstname is correct.\n')
    return username

def quiz():
    comp_choices = ['r', 'p', 's']
    comp_choice = ''
    user_choice = ''
    comp_score = 0
    user_score = 0
    i = 0
    while comp_score < 3 and user_score < 3:
        print('Paper,')
        time.sleep(0.2)
        print('Scissors,')
        time.sleep(0.2)
        print('Rock!\n')
        user_choice = input(f"Round {i} [r, p, s]: ")
        comp_choice = random.choice(comp_choices)
        if not user_choice in ('r' or 'p' or 's'):
            print('\nAn error occured. Make sure you put in r, p or s.')
            pass
        i += 1
        if user_choice == comp_choice:
            print('It was a draw!')
        elif user_choice == 'r':
            if comp_choice == 'p':
                print('Computer does paper! Your rock lost!')
                comp_score += 1
            if comp_choice == 's':
                print('Computer does scissors! Your rock wins!')
                user_score += 1
        elif user_choice == 'p':
            if comp_choice == 'r':
                print('Computer does rock! Your paper wins!')
                user_score += 1
            if comp_choice == 's':
                print('Computer does scissors! Your paper lost!')
                comp_score += 1
        elif user_choice == 's':
            if comp_choice == 'r':
                print('Computer does rock! Your scissors lost!')
                comp_score += 1
            if comp_choice == 'p':
                print('Computer does paper! Your scissors won!')
                user_score += 1
        print(f'\n{user_score}:{comp_score}\n')
    if comp_score == 3:
        print('You lost!\n:(')
    elif user_score == 3:
        print('You won!\n:)')
        

#-------main-------
intro(force_username())
quiz()
