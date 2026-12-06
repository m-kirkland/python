
import string

print(string.ascii_letters)

word = 'abcdefghg'

if word not in string.ascii_letters:
    print('not in ascii')
else:
    print(f'{word} is in ascii')
