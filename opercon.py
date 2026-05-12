''' OPERATORS & CONDITIONS
(1) OPERATORS
(2) CONDITIONS
(3) logical operators
'''
print("======OPERATORS======")
# Arithmetic operators: +, -,<, <=, >,>=, *, /, %, **, //, ==

a = 19
b = 5

result = a // b
left = a % b
print(f"the result:{result}, the left: {left}")

# a = a + 100
a += 100
print("a:", a)

print("b**2:", b**2)
print("b*b*b:", b**3)

print("="*20)

c = dict(name="John", age=30)
d = dict(name="John", age=30)
e = c
print("c == d:", c == d)
print(id(c), id(d), id(e))
print("c is d:", c is d)
print("c is e:", c is e)
