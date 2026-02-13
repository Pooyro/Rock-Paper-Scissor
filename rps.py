import random

print("welcome to the Game...\nThis Game Created by Pedram Ghaderi")

computer = random.choice(['rock','paper','scissor'])

print("------------------------------------------")
print("Your Choices Are: 1.Rock,2.Paper,3.Scissor")
print('------------------------------------------')
while True:
    x = int(input("The number entered must be 1 or 2 or 3!\n-----------\nPlease Enter Your Choice: "))
    print("----------------------")
    try:
        if x == 1 and computer == 'rock':
             print("Nobody won, it was a draw!")
        if x == 2 and computer == 'paper':
            print("Nobody won, it was a draw!")
        if x == 3 and computer == 'scissor':
            print('Nobody won, it was a draw!')
        if x == 1 and computer == 'scissor':
            print('Player Win!')
        if x == 1 and computer == 'paper':
            print('Computer Win!')
        if x == 2 and computer == 'rock':
            print('Player Win!')
        if x == 2 and computer == 'scissor':
            print('Computer Win!')
        if x == 3 and computer == 'rock':
            print('Computer Win!')
        if x == 3 and computer == 'paper':
            print('Player Win!')
    except ValueError:
        print('The number entered must be 1 or 2 or 3!,Try Again....')

    print("----------------------------------")    
    n = input("If You Want to go press'q'\nIf you want to play again press'a'\n:")
    if n == 'q':
        break
    else:
        pass

