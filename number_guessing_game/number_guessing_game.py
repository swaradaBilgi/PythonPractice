import random

def guess_the_first_number():
    # Welcome user to game and explain the rules
    print("Welcome to the Guess the Number game")
    print("I am thinking of a number between 1 and 100")
    print("You have 7 tries left")

    #Generate a random number bet 1 to 100
    Number = random.randint(1,100)
    number_of_tries = 7
    for tries_num in range(1,number_of_tries+1):
        try:
            user_guess = int(input(f"Turn number{tries_num}: Enter your guess: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if user_guess == Number:
            print("Congratulations! You won the game!") #won the game in x num of tries
            break
        elif (user_guess < 1) or (user_guess > 100):
            print("Your guess must be within 1 - 100")
        elif user_guess < Number:
            print("Your guess is too low please try a higher number")
        else:
            print("Your guess is too high please try a lower number")

        remain_tries = number_of_tries - tries_num

        if remain_tries > 0:
            print(f"You have {remain_tries} tries left")    #display no of tries remaining

if __name__ == '__main__':
    while True:
        guess_the_first_number()

        # add repeat mode
        play_again = input(f"Do you wish to play again? Press 'y' for yes and any other key for no: ")
        if play_again != "y":
            break
