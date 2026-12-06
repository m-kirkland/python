

import random

def guesser():
    answer = int(random.randint(1,10))
    guess=0
    guess_count=0

    while guess != answer:
        guess = int(input('\nGuess a number (1-10): '))
        guess_count += 1
        if guess == answer:
            print(f'\nYou guessed correctly!\nIt took you {guess_count} guesses.')
            break
        elif guess<answer:
            print('Incorrect. Your guess was too low.\n')
        elif guess>answer:
            print('Incorrect. Your guess was too high.\n')
            
guesser()
