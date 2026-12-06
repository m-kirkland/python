#------------------------------------------------
# name: Addition Quiz
# purpose: A quiz to test your addition skills.
# author: Michael Kirkland
# date: 16/08/2024
#------------------------------------------------

#-------libraries-------
import random

#-------functions-------

def force_num(rand_nums, i):
    while True:
        try:
            guess = int(input(f'Q{i+1}: What is {rand_nums[i*3]} + {rand_nums[i*3+1]} = '))
            return guess
        except: # makes sure the program doesn't crash
            print('\nAn error occured. Make sure you enter an integer.\n')
            pass # restarts the function

def force_name():
    MIN = 2
    MAX = 20
    while True:
        try:
            name = str(input('Your name: '))
            if not len(name) < MIN and not len(name) <= MAX and not name.isalpha():
                return name
        except:
            print("\nAn error occured. Make sure you don't enter numbers.\n")
            pass

#------------------------------------------------------------------------------
# The fill_list() function takes 2 numbers, their sums, and then appends all 3
# objects to a list. I've put this all in one list rather than three lists to
# minimize the amount of code and maximise optimization. It also means I don't
# get confused.
#------------------------------------------------------------------------------
def fill_list():
    for i in range(5):
        num1 = random.randint(1, 10)
        num2 = random.randint(1, 10)
        answer = num1 + num2
        rand_nums.append(num1)
        rand_nums.append(num2)
        rand_nums.append(answer)

#------------------------------------------------------------------------------
# The user is first prompted with the question which uses the numbers stored in
# the list which are conviniently multiples of 3; +0 (num1), +1 (num2) or +2
# (answer). Again, this was an attempt to minimize my work (it worked great).
# A try/except is used around the int() formatted guess variable to make
# sure the program doesn't crash when the user puts in a string or float.
#------------------------------------------------------------------------------
def quiz():
    global correct # allows the end() function to use 'correct' 
    correct = 0
    for i in range(5):
        guess = force_num(rand_nums, i)
        if rand_nums[i*3+2] == guess:
            print('Correct.\n')
            correct += 1 # increases how many the user got correct
        else:
            print('Incorrect.\n')

def end(): # simply prints how many correct. not in quiz because the try/except mucks it up.
    print(f'\nYou got {correct} correct.')

#-------main-------
rand_nums = []

fill_list()
quiz()
end()
