#write a program to guess a number and give reward
import random
key = random.randint(1, 10)
guess = int(input("Guess a number between 1 and 10: "))
if guess == key:
    print("Congratulations! You guessed the correct number.")
else:

    
    if guess < key:
        print("Sorry, the correct number was", key)
    else:
        print("Sorry, the correct number was", key)



        
