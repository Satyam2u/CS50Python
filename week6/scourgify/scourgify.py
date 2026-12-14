import sys
import csv


def main():
    file_name = sys.argv
    if len(file_name) < 3:
        sys.exit("Too few command-line arguments")
    elif len(file_name) > 3:
        sys.exit("Too many command-line arguments")
    try:
        correction(file_name[1],file_name[2])
    except FileNotFoundError:
        sys.exit(f"Could not read {file_name[1]}")


def correction(before, after):
    with open(before, "r", encoding="utf-8") as file_before, open(after, "w", encoding="utf-8", newline="") as file_after:
        reader = csv.DictReader(file_before)
        writer = csv.DictWriter(file_after, fieldnames= ["first", "last", "house"])
        writer.writeheader()
        for line in reader:
            last, first = line["name"].split(", ")
            writer.writerow({"first": first, "last": last, "house": line["house"]})


if __name__ == "__main__":
    main()
