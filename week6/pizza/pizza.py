import sys
import csv
from tabulate import tabulate

def main():
    menu_file = sys.argv
    if len(menu_file) < 2:
        sys.exit("Too few command-line arguments")
    elif len(menu_file) > 2:
        sys.exit("Too many command-line arguments")
    elif not menu_file[1].endswith(".csv"):
        sys.exit("Not a CSV file")
    try:
        print(menu_list(menu_file[1]))
    except FileNotFoundError:
        sys.exit("File does not exist")


def menu_list(menu_file):
    with open(menu_file, "r" , encoding="utf-8") as menu:
        pizza = csv.DictReader(menu)
        pizza_menu = list(pizza)
    return tabulate(pizza_menu, headers="keys", tablefmt="grid")


if __name__ == "__main__":
    main()
