'''Packages and Debugging
(1) python packages & core modules
(2) python & external packages and their installation, file structure, and usage
(3) debugging techniques and tools in Python, including common errors and how to resolve them
'''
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

with open("material/message.txt", "r") as your_file:
    content = your_file.read()
    print("your_file content:", content)
