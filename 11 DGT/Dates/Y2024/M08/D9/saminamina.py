##### ACHIEVED #####

## REQUIREMENTS ##
# You have to TEST and COMMENT

## TESTING ##
# Make a table for example INPUTS and the RESPONSE from the program.
# Also include what was EXPECTED and MAKE AN EXAMPLE of it.
# Practical examples, NOT 1-50.
# E.g. age = 21: Program runs without errors
# E.g. age = twentyone: Program crashes

## COMMENTING ##
# Inline commenting
# Should be sporadic: Trying to explain things that aren't apparently obvious.

## EXAMPLE ##
age = int(input('Enter your age: ')) # gets the user to enter
#                                      their age and formats
#                                      it as an integer




##### MERIT #####

## REQUIREMENTS ##
# You have to COMMENT, TEST and VALIDATE.

## EXAMPLE ##

#---------------------------------------------------
# function gets two integer inputs,
# adds a random number from 1-100 and return an int.
#---------------------------------------------------
def add(a, b):
    num  = random.randint(1,100) # using random library to get a random number from 1 to 100
    a += num
    return a + b # return type integer





##### EXCELLENCE #####

## REQUIREMENTS ##
# You have to COMMENT (reasoning), TEST (developed), VALIDATE and use TRY/EXCEPT.

## TESTING ##
# Test for inputs OUT of the expected boundary.
# E.g. Checking for blank inputs, strings for ints, floats for ints

try:
    age = int(input('Enter your age: '))
except:
    print('Incorrect input.')

if(not age >= 12 and not age <= 19): # runs when age is 12-19
    if(age != "" and not age.isalpha()): # checks for blanks and strings
        continue # asks again
else:
    break

## COMMENTING ##
# You have to reason why you chose to do your function the way you did.

## EXAMPLE ##

#-----------------------------------------------
# Checking the input for valid
# inputs. It will make sure the date
# entered is correct and won't trip out
# Reason I have looped it, is to force
# correct input
#-----------------------------------------------
while True:
    try:
        age = int(input('Enter your age [11-19]: ')) # getting int input
    except ValueError: # checks for value specific errors
        print('Error: You did not enter an integer.')
    except: # covers all other errors
        print('Error occured. Enter again.')

    if age >= 12 and age <= 19:
        if age.isalpha() or age == '':
            continue
        else:
            break
    else:
        print('Your entry was not between the range, try again.')
