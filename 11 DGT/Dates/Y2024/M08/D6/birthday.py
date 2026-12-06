

def verse1(punc):
    if punc == False:
        print('Happy birthday to you,\n')
    if punc == True:
        print('Happy birthday to you.')

def verse2(name):
    print(f'Happy birthday dear {name},\n')

name = input('Birthday recipient: ')

print('\n')

for i in range(1, 3):
    verse1(False)

verse2(name)

verse1(True)
