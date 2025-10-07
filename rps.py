
from random import choice

choices = ('r','s','p')
dic = {'p' : '📃' , 's': '✂' , 'r': '🚀'}


aiCho = choice(choices)

while True:
    userCho = input('Rock, Paper, or Scissors? (R/P/S): ').lower()

    if userCho not in choices:
        print('Invalid Input')
        continue

    if userCho == aiCho :
        print('Computer Choise -> ' + aiCho)
        print('Draw')

    if userCho == 's' and aiCho == 'Paper' or userCho == 'p' and aiCho == 'Rock' or userCho == 'r' and aiCho == 'Scissors':
        print(f'User Choice {dic[userCho]}')
        print(f'Computer Choice {dic[aiCho]}')
        print ('Win -_o')

    else :
        print(f'User Choice {dic[userCho]}')
        print(f'Computer Choice {dic[aiCho]}') 
        print('Computer Win ')