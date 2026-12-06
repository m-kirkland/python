#---------------------------------------------
# name: DreamWorld 2                         |
# purpose: A new and improved version of     |
#          the DreamWorld program.           |
# author: Michael Kirkland                   |
# date: 13/08/2024                           |
#---------------------------------------------

import time

#----------functions----------

def force_height():
    rides = [80, 'Log flume', 120, 'Strato', 130, 'Searide']
    height=int(input("What is your height in cm"))
    i=0
    while i<len(rides):
        if height>=rides[i]:
            print(f"The ride you can go on is {rides[i]}")
        else:
            print("Sorry, you are too short for {rides[i+1]}")
        i+=2
                  

#----------main----------

force_height()
