#Declare global variables
import random
number_to_guess=random.randint(1,100)
number_of_attempts=0
print('Welcome to the NUMBER_GUESS_GAME')
choice=(input("choose difficulty 'EASY' or 'HARD':")).upper()
if choice=='EASY':
    number_of_attempts = 10
elif choice=='HARD':
    number_of_attempts = 5
else:
    print("Invalid CHOICE!")
    exit(0)
while(number_of_attempts>0):
        print(f"you have {number_of_attempts} attempts to guess the number ")
        user_guess=int(input("Enter the number: "))
        number_of_attempts-=1

    
        if user_guess == number_to_guess:
            print(f"You guessed the correct number")
            exit(0)
        elif user_guess > number_to_guess:
            print("TO HIGH, Guess again")
        
        elif user_guess < number_to_guess:
            print("To Low, Guess again")
            

        print("\n")
print("YOU LOST,unable to guess")
