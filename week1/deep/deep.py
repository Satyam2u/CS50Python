def main():
    sCode = input("What is the Answer to the Great Question of Life, the Universe, and Everything? ").strip().lower()
    print(permission(sCode))

def permission(password):
    if password == "42" or password == "forty two" or password == "forty-two":
        return "Yes"
    else:
        return "No"

main()
