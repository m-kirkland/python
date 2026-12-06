
import random

num_of_names = 50

names = []
age = []

for i in range(1, (num_of_names+1)):
    name = 'Name' + str(i)
    names.append(name)

for i in range(len(names)):
    age.append(random.randint(5, 20))

for i in range(0, len(names)):
    print('Name: ', names[i], '\nAge: ', age[i], '\n')

