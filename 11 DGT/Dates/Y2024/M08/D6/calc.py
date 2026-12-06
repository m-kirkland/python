
def calc():
    function = input('Input (a, s, m, d): ')
    num1 = int(input('First number: '))
    num2 = int(input('Second number: '))
    if function == 'a':
        result = num1 + num2
        print(f'\n{num1} + {num2} = {result}\n')
    elif function == 's':
        result = num1 - num2
        print(f'\n{num1} - {num2} = {result}\n')
    elif function == 'm':
        result = num1 * num2
        print(f'\n{num1} X {num2} = {result}\n')
    elif function == 'd':
        if num1 == 0:
            print('\nDivide by 0 error: 0 / anything = 0\n')
            main()
        if num2 == 0:
            print('\nDivide by 0 error: 0 / anything = 0\n')
            main()
        result = num1 / num2
        print(f'\n{num1} / {num2} = {result}\n')
    else:
        print('\nPlease enter a, s, m or d.\n')
        main()

def main():
    while True:
        calc()

print('''

Calculator:

a: Addition for 2 numbers
s: Subtraction for 2 numbers
m: Multiplication for 2 numbers
d: Division for 2 numbers
''')

main()

