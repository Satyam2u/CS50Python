def main():
    fuel = fuel_status()
    if fuel <= 1:
        print("E")
    elif fuel >= 99:
        print("F")
    else:
        print(f"{fuel}%")

def fuel_status():
    while True:
        try:
            x, y = input("Fraction: ").split("/")
            x = int(x)
            y = int(y)
            if x < 0 or y <= 0 or x > y:
                raise ValueError()
            return round(x/y*100)
        except (ValueError, ZeroDivisionError):
            pass

main()
