''' TUPLES
- Tuples are immutable sequences, typically used to store collections of heterogeneous data.
- They are defined by enclosing the elements in parentheses ().
- Once a tuple is created, its elements cannot be modified, added, or removed.
- Tuples can contain elements of different data types, including other tuples.
- They support indexing and slicing, allowing you to access individual elements or subsets of the tuple.
- Tuples are often used to represent fixed collections of items, such as coordinates, RGB color values, or database records.
- They can be used as keys in dictionaries due to their immutability, while lists cannot.
(1) what is a tuple?
(2) unpacking arguments
(3) zip function
'''
print("===== 1) what is a tuple? ====")
# Java, PHP, Nodejs, --> arrays = python --> list

# literal
numbs = [1, 2, 3, 4, 5]
# print(numbs)

# constructor
letters = list('hello world')
# print(letters)

fruits = ['apple', 'banana', 'cherry']
print("before:", fruits)
fruits[0] = 'grape'
print("after:", fruits)

# we cannot change the value of a tuple
animals = ('cat', 'dog', 'rabbit')
tuple_onj = ("MIT", 100, True)
print(animals[1])
print(tuple_onj[0])

# This will raise a TypeError because tuples are immutable
# animals[1] = 'hamster'
# This will raise a TypeError because tuples are immutable
# tuple_onj[0] = "Harvard"

print("===== 2) unpacking arguments ====")
# try to avoid these:
people = "alice", "bob", "charlie"
animals = "elephant",

groups = ["MIT", "FLEXY", "DEVEX", "MG"]
# (x, y, z, w) = groups
(x, y, *z) = groups
# print(f"x: {x}, y: {y}, z: {z}, w: {w}")
print(f"x: {x}, y: {y}")
# z is a list of the remaining elements in groups after unpacking x and y
print(f"z: {z}")

# *args --> tuple of arguments


def calculate(*args):
    print("*args >", args)
    total = 1
    for n in args:
        total *= n
        print(f"total value: {total}")
    return total

# CALL


calculate(2, 3, 4)
print("==========")
calculate(5, 6)
print("==========")
calculate(7)

print("===========")

# **kwargs --> dict of keyword arguments


def introduce(**kwargs):
    print(f"the type of (**kwargs) value: {type(kwargs)}")
    print(f"I am {kwargs['name']} and I am {kwargs['age']} years old.")


# CALL
introduce(name="Alice", age=30)

# This will work, but 'city' will be ignored in the function
introduce(name="Bob", age=25, city="New York")

print("=======")
# **args and **kwargs can be used together in the same function definition, but *args must come before **kwargs.


def example(*args, **kwargs):
    print(f"*args: {args}")
    print(f"**kwargs: {kwargs}")


# CALL
example(1, 2, 3, "hi", True,  name="Alice", age=30)
''' *args will capture all the positional arguments as a tuple,
 while **kwargs will capture all the keyword arguments as a dictionary.
   In this example, *args will contain (1, 2, 3, "hi", True) and
     **kwargs will contain {'name': 'Alice', 'age': 30}.
'''
print("=== zip ====")

tuple1 = (1, 2, 3, 4)
tuple2 = ('a', 'b', 'c')

zipped = zip(tuple1, tuple2)
print("zipped object:", zipped)
result = list(zipped)
print(f"zipped result: {result}")
