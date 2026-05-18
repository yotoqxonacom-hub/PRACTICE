'''Packages and Debugging
(1) python packages & core modules
(2) python & external packages and their installation, file structure, and usage
(3) debugging techniques and tools in Python, including common errors and how to resolve them
'''
from PIL import Image
import turtle
print("==== Python Packages and core modules ===")
''' Python packages --> core, file, external '''

# core packages
# t = turtle.Turtle()
# t.shape("turtle")
# t.speed(1)
# t.circle(200)

# turtle.done()

print("======")

my_file = open("material/message.txt", "r")
try:
    content = my_file.read()
    print("my_file content:", content)
finally:
    my_file.close()

    print("======")
# with --> context manager, it automatically handles the closing of the file after the block of code is executed, even if an error occurs. This ensures that resources are properly released and prevents potential memory leaks or file locks.
with open("material/message.txt", "r") as your_file:
    content = your_file.read()
    print("your_file content:", content)

print("=== package manager & external packages ===")
'''PACKAGE MANAGER: pip, conda, poetry, etc.
NODEJS: npm, yarn, etc.
PHP: composer, etc.
MACOS: homebrew, etc.
'''
# external packages --> https://pypi.org/import Image
# from PIL import Image
with Image.open("material/example.png") as img_object:
    resized_img = img_object.resize((200, 200))
    resized_img.save("material/resized.png")
    resized_img.show()

print("=== debugging techniques and tools in Python ===")


def get_summary(*args):
    total_amount = 0
    for a in args:
        total_amount += a
    return total_amount  # find the bag of the error, the return statement is inside the for loop, it will return the total_amount after the first iteration, which is not the intended behavior. To fix this, we need to move the return statement outside of the for loop.


test = 100
result = get_summary(1, 2, 3, 4, 5)
print("Summary:", result)
