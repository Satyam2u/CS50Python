def main ():
    year, month, date = take_input()
    print(f"{year:04}-{month:02}-{date:02}")

def take_input():
    months_list = [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December"
    ]
    while True:
        try:
            timeline = input("Date: ").strip()
            if "/" in timeline:
                month, date, year = timeline.split("/")
                month, date, year = int(month), int(date), int(year)
                if 0 < month <= 12 and 0 < date <= 31 and year > 0:
                    return year, month, date
            else:
                month_date, year = timeline.split(",")
                month_name, date = month_date.strip().split(" ")
                month, date, year = months_list.index(month_name.title()) + 1, int(date), int(year)
                if 0 < date <= 31 and year > 0:
                    return year, month, date
        except ValueError:
            pass

main()
