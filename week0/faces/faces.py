def main ():
    message = input("Enter your message. ")
    print(convert(message))

def convert(mes):
    sentence = mes.replace(":)","🙂").replace(":(","🙁")
    return sentence

main()
