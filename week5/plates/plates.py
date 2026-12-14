def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if s[0:2].isalpha() and 2 <= len(s) <= 6 and s.isalnum():
        for i in range(len(s)):
            if s[i].isdigit():
                if s[i] != "0" and s[i:].isdigit():
                    return True
                else:
                    return False
        return True
    else:
        return False


if __name__ == "__main__":
    main()
