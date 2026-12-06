#---------------------------------------------
# name: DreamWorld 2                         |
# purpose: A new and improved version of     |
#          the DreamWorld program.           |
# author: Michael Kirkland                   |
# date: 13/08/2024                           |
#---------------------------------------------

import time

#----------functions----------
def eligibility():
    try:
        height = int(input("Your height [cm]: "))
    except ValueError:
        print('\nHeight should be an integer.\nE.g. 132 or 64. NOT 132.1 or 64.5.')
        return

    try:
        age = int(input('Your age [years]: '))
    except ValueError:
        print('\nAge should be an integer.\nE.g. 3 or 7. NOT 3.1 or 7.8.')
        return

    eligible = []

    if height < 80 and age >= 3 and age <= 8:
        eligible.append('Fortress of Fun')

    elif height > 80 and age > 8:
        if height >= 80:
            eligible.extend(['Log Flume', 'Gold Rush', 'Family Karts (Passenger only)', 'Dogems (Passenger only)'])

        if height >= 90:
            eligible.extend(['Los Banditos', 'Robot Riot'])

            if height >= 120:
                eligible.extend(['Fearfall', 'Invader', 'Corkscrew Roller Coaster', 'Bumper Boats'])

                if height >= 150:
                    eligible.extend(['Stratosfear', 'Family Karts', 'Scorpion Karts'])

    elif age < 3:
        time.sleep(1)
        print('\n\nYou are not eligible for anything.')

    if eligible:
        time.sleep(1)
        print('\n\nYou are eligible for the following rides:\n')
        time.sleep(0.3)
        for ride in eligible:
            time.sleep(0.3)
            print('\n', ride)
    else:
        time.sleep(1)
        print('\n\nYou are not eligible for any rides.')

#----------main----------

while True:
    print('\n')
    eligibility()
