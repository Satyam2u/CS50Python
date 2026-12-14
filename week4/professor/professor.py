import random


def main():
    level = get_level()
    score = 0
    for i in range(10):
        x = (generate_integer(level))
        y = (generate_integer(level))
        chance = 1
        while chance <= 3:
            try:
                user_answer = int(input(f"{x} + {y} = "))
                if user_answer == x + y:
                    score += 1
                    break
                else:
                    raise ValueError
            except ValueError:
                print("EEE")
                if chance == 3:
                    print(f"{x} + {y} = {x+y}")
                chance += 1

        i += 1
    print("Score: ", score)


def get_level():
    while True:
        try:
            level = int(input("Level: "))
            if 0 < level <= 3:
                return level
        except ValueError:
            pass


def generate_integer(level):
    if level == 1:
        return random.randint(0,9)
    elif level == 2:
        return random.randint(10,99)
    elif level == 3:
        return random.randint(100,999)
    else:
        raise ValueError

if __name__ == "__main__":
    main()
