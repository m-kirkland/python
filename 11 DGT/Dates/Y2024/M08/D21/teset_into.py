def intro(name):
    MAX = 17
    difference = MAX - round(len(name)/2)
    spaces = ' ' * difference
    line = "   | |" + spaces + f"Welcome, {name}!" + spaces + "| |"
    print(f'''
 __| |____________________________________________| |__
(__   ____________________________________________   __)
   | |                                            | |
{line}
   | |                                            | |
   | |     Guess the coin flip 3 times before     | |
   | |                the computer.               | |
   | |                                            | |
 __| |____________________________________________| |__
(__   ____________________________________________   __)
   | |                                            | |
''')

while True:
    name = input("Input: ")
    intro(name)
