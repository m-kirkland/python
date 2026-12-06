'''
    author: Michael Kirkland
    date: 5/07/24
    description: countdown
'''

#----libraries-------------
import time

#----functions-------------

def sleep(seconds):
    return time.sleep(seconds)

def whileloop():
    print('While loop countdown:\n')
    
    i = 10
    
    while i>0:
        print(i)
        sleep(1)
        i -= 1

    for i in ['L','a','u','n','c','h']:
        print(i, end=' ')

def rangeloop():
    print('\n\nFor i in range countdown:\n')
    
    for i in range (10,0,-1):
        print(i)
        sleep(1)
        
    for i in ['L','a','u','n','c','h']:
        print(i, end=' ')

#----main routine----------

whileloop()

sleep(0.5)

rangeloop()

