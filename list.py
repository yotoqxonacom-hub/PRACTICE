'''LISTS
(1) working with lists
(2) list methods
(3) lambda function
(4) enumerate, map, filter
'''
print("====(1) working with lists====")
# Java, PHP, Nodejs, --> arrays = python --> list

# literal
person = {"name": "Alice", "age": 30, "city": "New York"}  # dictionary
people = ("Andrew", "Bob", "Charlie")  # tuple
groups = ["MIT", "FLEXY", "DEVEX", "MG"]  # list
for team in groups:
    print(f"the team is: {team}")

# constructor
result = list(" Hello world ")
print(f" the letter: {result} and the length of letters: {len(result)}")

print("==========")
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
a = fruits[0]  # access the first element
b = fruits[0:2]  # access a slice of the list (from index 0 to 2)
c = fruits[::3]  # access every third element
d = fruits[::-1]  # access the list in reverse order
print(f"a: {a}, b: {b}, c: {c}, d: {d}")

print("===== (2) list methods =====")
# append(), insert(), remove(), pop(), clear(), index(), sort(), reverse()

letters = ["a", "d", "b"]
letters.append("c")  # add an element to the end of the list
print(f"the letters after append: {letters}")

letters.insert(0, "e")  # insert an element at a specific index
print(f"the letters after insert: {letters}")

size = len(letters)-1  # get the length of the list
result1 = letters.pop(size)  # remove and return the last element of the list
print(f"the popped element: {result1} and the letters after pop: {letters}")

result2 = letters.pop(0)  # remove and return the first element of the list
print(f"the popped element: {result2} and the letters after pop: {letters}")

print("==========")
animals = ["cat", "dog", "rabbit", "hamster", "capybara"]
print("animals:", animals)

animals.remove("hamster")  # remove the first occurrence of a specific value
print("animals after remove:", animals)

del animals[2:4]  # remove a slice of the list (from index 2 to 4)
print("animals after del:", animals)

# get the index of the first occurrence of a specific value
exist = animals.index("cat")
print("cat exist at index:", exist)

animals.clear()  # remove all elements from the list
print("animals after clear:", animals)

if "cat" in animals:
    print("index of cat:", animals.index("cat"))
else:
    print("cat does not exist in the list")

print("==========")
numbers = [5, 2, 9, 1, 5, 6]
numbers.sort()  # sort the list in ascending order
print("numbers default:", numbers)

numbers.sort(reverse=True)  # sort the list in descending order
print("numbers reverse:", numbers)

# immutable --> sorted function & index() method
numbs = [5, 2, 9, 1, 7, 6]
new_numbs = sorted(numbs)  # return a new sorted list
print(f"numbs: {numbs}, new_numbs: {new_numbs}")

print("===== lambda function =====")
# lambda function --> anonymous function
def calculate(x, y): return x * y


result = calculate(5, 6)
print("the result of calculate:", result)


people = [
    ("Alice", 30),
    ("Bob", 25),
    ("Charlie", 35),
    ("David", 28),
    ("Eve", 32)
]

people.sort()
print("people(1):", people)

# sort by age by lambda function
people.sort(key=lambda person: person[1])
print("people(2):", people)


print("=== enumerate, map, filter ===")
# enumerate() --> index and value of a list
animals = ["cat", "dog", "rabbit", "hamster"]  # list of animals
for element in enumerate(animals):
    print("the element :", element)

print("==========")
for (index, value) in enumerate(animals):
    print(f"the element at index {index} and value: {value}")

print("==========")
# similar in dictionaries
car_obj = dict(brand="Toyota", year=2020)
# return a view object of the dictionary's items (key-value pairs)
result = car_obj.items()
for (key, value) in result:
    print(f"the key: {key} and the value: {value}")

print("==========")
# map() --> apply a function to all elements in a list
cars = [
    ("Ferrari", 78),
    ("Toyota", 87),
    ("Audi", 116),
    ("BMW", 109),
    ("Pagani", 33)
]

# for car in cars:
#  new_cars.append(car[0])
# print("the new cars:", new_cars)

# using map() to achieve the same result
result_map = map(lambda car: car[0], cars)  # return a map object
print(f"the result map: {result_map} and type: {type(result_map)}")
new_cars = list(result_map)  # convert the map object to a list
print("the new cars:", new_cars)

print("==========")

# filter() --> filter elements in a list based on a condition
result_filter = filter(lambda car: car[1] > 80, cars)  # return a filter object
print(f"the result filter: {result_filter} and type: {type(result_filter)}")
new_cars_filter = list(result_filter)  # convert the filter object to a list
print("the new cars (using filter):", new_cars_filter)
