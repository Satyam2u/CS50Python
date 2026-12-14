from datetime import date
import sys
import inflect


convert = inflect.engine()


def main():
    dob = input("Date of Birth: ")
    try:
        print(time_in_minutes(dob))
    except ValueError:
        sys.exit("Invalid date")

def time_in_minutes(dob):
    birth_date = date.fromisoformat(dob)
    today_date = date.today()
    difference_date = today_date - birth_date
    days = difference_date.days
    minutes = days*24*60
    minutes_in_words = convert.number_to_words(minutes, andword="")
    return f"{minutes_in_words.capitalize()} minutes"


if __name__ == "__main__":
    main()
