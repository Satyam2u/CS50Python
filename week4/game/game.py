import random

def main():
    while True:
        try:
            level = int(input("Level: "))
            if level > 0:
                guess(level)
                break
            else:
                raise ValueError
        except ValueError:
            pass

def guess(level):
    num_to_guess = random.randint(1,level)
    while True:
        try:
            guess = int(input("Guess: "))
            if num_to_guess == guess:
                print("Just right!")
                break
            elif 0 < guess < num_to_guess:
                print("Too small!")
            elif num_to_guess < guess:
                print("Too large!")
            else:
                raise ValueError
        except ValueError:
            pass

main()
