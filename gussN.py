from random import randint

while True :
    numG = randint(1,100)
    print(numG)
    answer = input('Gusse Number Between 1 to 100: ')
    if answer < numG :
        print('Tow Low')
    if answer > numG :
        print ('Tow High')
    if answer == numG : 
        print(f'Nice You Get The Right Number : {numG}') 
        break
    else : print('not Valid')