def main():
    greet = input("Greeting: ").strip().lower()
    print(earn_dollers(greet))

def earn_dollers(greet):
    if greet.startswith("hello"):
        return "$0"
    elif greet.startswith("h"):
        return "$20"
    else:
        return "$100"

main()
