import re
import sys

def main():
    print(convert(input("Hours: ")))

def convert(s):
    pattern = r"^([1-9]|1[0-2])(?::([0-5][0-9]))? (AM|PM) to ([1-9]|1[0-2])(?::([0-5][0-9]))? (AM|PM)$"
    matches = re.search(pattern, s)
    if matches:
        h1, m1, p1, h2, m2, p2 = int(matches.group(1)), matches.group(2), matches.group(3), int(matches.group(4)), matches.group(5), matches.group(6)
        if (p1 == "PM" and 0 < h1 < 12):
            h1 += 12
        if (p1 == "AM" and h1 == 12):
            h1 = 0
        if (p2 == "PM" and 0 < h2 < 12):
            h2 += 12
        if (p2 == "AM" and h2 == 12):
            h2 = 0
        if m1 == None:
            m1 = "00"
        if m2 == None:
            m2 = "00"
        return f"{h1:02d}:{m1} to {h2:02d}:{m2}"
    else:
        raise ValueError()

if __name__ == "__main__":
    main()
