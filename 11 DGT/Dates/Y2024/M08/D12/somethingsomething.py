def happy(verse, runs, multi):
    for i in range(0, runs):
        if verse == 1:
            print('Happy birthday to you.')
        elif verse == 2:
            if multi == True:
                print('Happy birthday. Happy birthday.')
            elif multi == False:
                print('Happy birthday')
            

happy(1, 2, 0)
happy(2, 1, True)
happy(1, 3, 0)
happy(2, 1, True)
happy(1, 1, 0)
happy(2, 2, False)
happy(1, 3, 0)
happy(2, 1, True)
