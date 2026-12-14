def main():
    message = input("Input: ")
    post = shorten(message)
    print("Output:", post)


def shorten(word):
    post = ""
    for letter in word:
        if letter.lower() not in "aeiou":
            post += letter
    return post


if __name__ == "__main__":
    main()
