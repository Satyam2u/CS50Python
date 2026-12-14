import inflect

def main():
    names = []
    while True:
        try:
            name = input("Name: ").strip()
            names.append(name)
        except EOFError:
            print()
            break

    formated_names = inflect.engine().join(names)
    print("Adieu, adieu, to", formated_names)

main()
