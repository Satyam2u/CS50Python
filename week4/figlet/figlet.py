import pyfiglet, random, sys
figlet = pyfiglet.Figlet()

def main():
    if len(sys.argv) == 1:
        text = input("Input: ").strip()
        font_style = random.choice(figlet.getFonts())
    elif len(sys.argv) == 3 and (sys.argv[1] == "-f" or sys.argv[1] == "--font") and sys.argv[2] in figlet.getFonts():
        text = input("Input: ").strip()
        font_style = sys.argv[2]
    else:
        sys.exit("Invalid usage")

    figlet.setFont(font=font_style)
    print("Output:")
    print(figlet.renderText(text))

main()
