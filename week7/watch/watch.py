import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):
    if src := re.search(r'\<iframe .*src="https?://(www\.)?youtube\.com/embed/(?P<video_id>[a-zA-Z0-9_-]+)".*\>\</iframe\>', s):
        return f"https://youtu.be/{src.group('video_id')}"
    else:
        return None


if __name__ == "__main__":
    main()
