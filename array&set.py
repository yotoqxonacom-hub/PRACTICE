'''Array & Set
(1) Array
(2) Set
(3) specific operators with set
'''

from array import array
# (1) Array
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
