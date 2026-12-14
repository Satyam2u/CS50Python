def main():
    grocery = take_input()
    show_output(grocery)

def take_input():
    obj = {}
    while True:
        try:
            key = input().upper()
            if key in obj:
                obj[key] += 1
            else:
                obj[key] = 1
        except EOFError:
            return obj

def show_output(grocery):
    for no_item in sorted(grocery.keys()):
        print(grocery[no_item],no_item)

main()
