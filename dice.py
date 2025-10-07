from random import randint



while True :
    print ("Roling Dice (y/n)?")
    choise = input().lower()
    num1  = randint(1,6)
    num2 = randint(1,6)
    if choise == "y":
        print (f'({num1},{num2})')
        
    elif choise == "n" :
        print('Thank you for visiting us')
        break

    else : print("sorry invalid input")

