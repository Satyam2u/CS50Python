def main():
    x, y ,z = input("Expression: ").split(" ")
    print(f"{calculator(float(x), y, float(z)):.1f}")

def calculator(operator1, operation, operator2):
    match operation:
        case "+":
            return (operator1 + operator2)
        case "-":
            return (operator1 - operator2)
        case "*":
            return (operator1 * operator2)
        case "/":
            return (operator1 / operator2)

main()
