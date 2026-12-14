import os
import sys
from PIL import Image
from PIL import ImageOps


def main():
    image_list = sys.argv
    if len(image_list) < 3:
        sys.exit("Too few command-line arguments")
    if len(image_list) > 3:
        sys.exit("Too many command-line arguments")
    _, first_ext = os.path.splitext(image_list[1])
    _, second_ext = os.path.splitext(image_list[2])
    valid_ext = ['.png', '.jpg', '.jpeg']
    if first_ext.lower() not in valid_ext:
        sys.exit("Invalid input")
    if second_ext.lower() not in valid_ext:
        sys.exit("Invalid output")
    if first_ext.lower() != second_ext.lower():
        sys.exit("Input and output have different extensions")
    try:
        wear_shirt(image_list)
    except FileNotFoundError:
        sys.exit("Input does not exist")


def wear_shirt(image_list):
    first_image = image_list[1]
    second_image = image_list[2]
    with Image.open("shirt.png") as shirt, Image.open(first_image) as photo:
        created_image = ImageOps.fit(photo,shirt.size)
        created_image.paste(shirt, shirt)
        created_image.save(second_image)


if __name__ == "__main__":
    main()
