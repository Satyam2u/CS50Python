def main():
    message = input("Input: ")
    post(message)

def post(message):
    print("Output:",end="")
    for letter in message:
        if letter.lower() not in "aeiou":
            print(letter, end="")
    print()

main()
