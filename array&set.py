'''Array & Set
(1) Array
(2) Set
(3) specific operators with set
'''
from array import array
print("==== array ====")

# (1) Array --> Array is a collection of items stored at contiguous memory locations. It is a data structure that can hold a fixed number of values of the same type. Arrays are used to store multiple values in a single variable, instead of declaring separate variables for each value.
numbers = array('i', [1, 2, 3, 4, 5])
print("numbers(1):", numbers)

numbers.append(6)
numbers.insert(0, 9)
print("numbers(2):", numbers)

numbers.remove(3)
numbers.pop()
print("numbers(3):", numbers)

del numbers[0:3]
print("numbers(4):", numbers)

print("==== Set ====")

# {set}--> A set is an unordered collection of unique elements. It is a data structure that can hold multiple values, but it does not allow duplicate values. Sets are used to store distinct items and perform mathematical operations like union, intersection, and difference.
new_numbers = array('i', [1, 2, 3, 4, 5])
my_set = set(new_numbers)
print(f"my_set(1): {my_set} and type: {type(my_set)}")

my_set.add(6)
print(f"my_set(2): {my_set}")

my_set.add(2)
print(f"my_set(3): {my_set}")

print("==== specific operators ====")

# | (union) --> The union operator combines the elements of two sets and returns a new set that contains all the unique elements from both sets.
# & (intersection) --> The intersection operator returns a new set that contains only the elements that are present in both sets.
# - (difference) --> The difference operator returns a new set that contains the elements that are present in one set but not in the other.
# ^ (symmetric difference) --> The symmetric difference operator returns a new set that contains the elements that are present in either of the sets but not in both sets.

a = {30, 40, 50}
b = {40, 50, 60}

result1 = a | b
result2 = a & b
result3 = a - b
result4 = a ^ b

print(f"Union of a and b: {result1}")
print(f"Intersection of a and b: {result2}")
print(f"Difference of a and b: {result3}")
print(f"Symmetric difference of a and b: {result4}")
