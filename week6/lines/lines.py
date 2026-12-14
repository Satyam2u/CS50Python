import sys


def main():
    file_name = sys.argv
    if len(file_name) < 2:
        sys.exit("Too few command-line arguments")
    elif len(file_name) > 2:
        sys.exit("Too many command-line arguments")
    elif not file_name[1].endswith(".py"):
        sys.exit("Not a Python file")
    try:
        print(count_lines(file_name[1]))
    except FileNotFoundError:
        sys.exit("File does not exist")


def count_lines(file_name):
    with open(file_name, "r" , encoding="utf-8") as file:
        reader =file.readlines()
        count = 0
        for line in reader:
            if line.lstrip().startswith("#") or len(line.strip()) == 0:
                continue
            else:
                count += 1
        return count

if __name__ == "__main__":
    main()
