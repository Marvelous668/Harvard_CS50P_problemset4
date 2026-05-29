import random


# while True:
#     level = input("Level: ")
#     if level.isnumeric():
#         level = int(level)
#         if level > 0:
#             break

# number_to_guess = random.randint(1, level)

# while True:
#     guessed_number = input("Guess: ")
#     if guessed_number.isnumeric():
#         guessed_number = int(guessed_number)

#     if guessed_number < number_to_guess:
#         print("Too Small")
#     elif guessed_number > number_to_guess:
#         print("Too large")
#     else:
#         print("Just right")
#         break



def main():
    level = get_level()

    number_to_guess = random.randint(1, level)

    while True:
        guess = get_guess()

        if check_guess(guess, number_to_guess):
            break

def get_level():
    while True:
        level = input("level: ")

        if level.isnumeric():
            level = int(level)
            if level > 0:
                return int(level)
            

def get_guess():
    while True:
        guess = input("Guess: ")

        if guess.isnumeric():
            guess = int(guess)
            if guess > 0:
                return int(guess)
            

def check_guess(guess, target):
    if guess < target:
        print("Too small")
        return False
    
    if guess > target:
        print("Too Large")
        return False
    
    print("Just right")
    return True


main()


