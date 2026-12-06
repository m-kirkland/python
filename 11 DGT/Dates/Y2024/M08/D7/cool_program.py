
import time
import random

def yap():
    print('Yap\n')

def shut_carl_up(intensity):
    print(f'\nShutting Carl up with {intensity} intensity.\n')
    time.sleep(intensity)

while True:
    for i in range(random.randint(1,10)):
        yap()
    shut_carl_up(random.randint(1,10))
