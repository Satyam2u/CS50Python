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
                if s[i] == "0" or not s[i:].isdigit():
                    return False
                else:
                    return True
        return True
    else:
        return False

main()
