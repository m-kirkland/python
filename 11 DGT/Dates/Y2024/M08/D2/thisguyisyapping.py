
foods = ['Apples', 'Elder Berries', 'Pears', 'Pinepples']

foods_len = len(foods)
num = 0
loop = 'c'
while(loop != 'q'):
    print(foods[num])
    num += 1
    if(num == foods_length):
        loop = input('Enter "q" to quit: ')
