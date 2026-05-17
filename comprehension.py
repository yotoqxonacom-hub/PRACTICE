''' Comprehension
(1) what is comprehension
(2) set & dictionary comprehension
'''
print("==== what is comprehension & list comprehension ====")
# comprehension acts like spread operator in array and set. It is a concise way to create lists, sets, or dictionaries by applying an expression to each item in an iterable. Comprehensions can be used to filter items, transform items, or create new collections based on existing ones.

''' Comprehension general syntax:
a] *iterable
b] <expression> for <item> in <iterable>
c] <expression> for <item> in <iterable> if <condition> (optional)
'''
# list comprehension
numbers = [1, 2, 3, 4, 5]
# a version of list_numbers = [number for number in numbers]
list_numbers = [*numbers]
print("list_numbers(1):", list_numbers)
print(numbers is list_numbers)  # False
print(id(numbers), id(list_numbers))  # different memory locations

print("==========")

people = [("Alice", 30), ("Bob", 25), ("Charlie", 35)]
list_people = [person[0] for person in people]  # b version
print("list_people:", list_people)

print("==========")
cars = [
    ("Ferrari", 78),
    ("Toyota", 87),
    ("Audi", 116),
    ("BMW", 109),
    ("Pagani", 33)
]
list_cars = [car[0] for car in cars if car[1] > 81]
print("list_cars:", list_cars)

print("==== set & dictionary comprehension ====")
# set comprehension
numbs = [9, 2, 5, 1, 7, 6, 2, 9, 5]
set_numbs = {*numbs}
print("set_numbs:", set_numbs)

dict_people = {person[0]: person[1] for person in people}
print("dict_people:", dict_people)

dict_people2 = {person[0]: person[1] for person in people if person[1] > 29}
print("dict_people2:", dict_people2)
