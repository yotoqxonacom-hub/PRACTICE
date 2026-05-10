''' OBJECTS
(1) What is object
(2) Iterable objects & RANGE
(3) DICTIONARY
(4) Error handling system
'''

import array  # package / module
import math  # package
from math import ceil
print("===== What is object ======")
# An object has state and method properties
# Everything is object in Python !

print(type('Hello World'))
print(type(100))
print(type(True))
print(type(array))
print(type(math))

# Paradigm --> Functional Programming & OOP
# OOP 4 CONCEPTS --> Abstraction | Encopsulation | Inheritance | Polimorphism

result1 = math.ceil(97.7)  # Call
print("result1:", result1)

result2 = ceil(98.7)
print("result2:", result2)


print("===== Error handling system ======")
car_dict = dict(name="Tayota", year="2026", electric=True)

try:
    print("===== passed here ======")
    a = car_dict.speed
    result = car_dict["origin"]
    print("result:", result)
except KeyError as err:
    print("No origin state properety found:", err)
except AttributeError as err:
    print("Attribute erroe:", err)
else:  # bexato ishlasa ishga tushadi.
    print("Executed succesfully without errors")
finally:  # mustaqil eng oxirida ishga tushadigan mantiq
    print("Final closing logic")
