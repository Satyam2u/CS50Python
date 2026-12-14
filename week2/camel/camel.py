def main():
    camelCase = input("camelCase: ").strip()
    print("snake_case:", snake_case(camelCase))

def snake_case(camelCase):
    snakeCase = ""
    for letter in camelCase:
        if letter.isupper():
            snakeCase += "_" + letter.lower()
        else:
            snakeCase += letter
    return snakeCase

main()
