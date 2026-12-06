
import random

def quiz():
    randomlist = []
    correct = 0

    for i in range(0,5):
        n = random.randint(1,30)
        randomlist.append(n)

    for i in range(0,len(randomlist)):
        guess = int(input('Guess {}: '.format(i+1)))
        if guess == randomlist[i]:
            correct += 1

    return correct

correct = quiz()

print(f'You got {correct} correct.')
