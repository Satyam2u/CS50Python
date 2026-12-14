from validators import email
from validator_collection import checkers


def main():
    print(check(input("What's your email address? ")))


def check(email_id):
    return "Valid" if email(email_id) else "Invalid"
    # return "Valid" if checkers.is_email(email_id) else "Invalid"


if __name__ == "__main__":
    main()
