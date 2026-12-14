import emoji

def main():
    emoji_name = input("Input: ")
    emoji_symbol = emoji.emojize(emoji_name,language='alias')
    print("Output:",emoji_symbol)

main()
