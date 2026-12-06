

while True:
    age_input = input('Age: ')
    try:
        age = int(age_input)
    except:
        print('\nYour age has to be an integer (E.g. 14, 15, 16).\n')
    else:
        if age >= 12 and age <= 19:
            print(f'Your age ({age}) passed through!')
        else:
            print(f'Your age ({age}) did not pass!\nYou have to be 12-19 years old.')
            
