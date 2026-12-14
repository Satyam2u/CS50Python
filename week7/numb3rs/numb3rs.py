import re
import sys


def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    pattern = r"^(\d+)\.(\d+)\.(\d+)\.(\d+)$"
    matches = re.search(pattern, ip)
    try:
        g1 = matches.group(1)
        g2 = matches.group(2)
        g3 = matches.group(3)
        g4 = matches.group(4)
    except AttributeError:
        return False
    formatted = g1 == str(int(g1)) and g2 == str(int(g2)) and g3 == str(int(g3)) and g4 == str(int(g4))
    in_range = 0<=int(g1)<=255 and 0<=int(g2)<=255 and 0<=int(g3)<=255 and 0<=int(g4)<=255
    return formatted and in_range


if __name__ == "__main__":
    main()
