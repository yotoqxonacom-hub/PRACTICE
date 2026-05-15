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
# == => compares values
# is => compares memory addresses

print("======CONDITIONS======")  # conditions: truthy and falsy values

x = 10

if x > 50:
    print("Case A")
elif x > 20:
    print("Case B")
else:
    print("Case C")

print("====== LOGICAL OPERATORS ========")

age = 20
person = "adult"

# if age > 16:
# person = "adult"
# else:
# person = "child"

print("person:", person)

# Ternary operator
person = "adult" if age > 18 else "minor"
print("person:", person)

# and, or, not: and => True if both conditions are true, or => True if at least one condition is true, not => negates the condition

is_student = True
is_admin = False
is_guest = True
is_parent = True

if not is_student:
    print("Welcome, doyou wanna be a student!")
elif is_admin:
    print("please go to this office")
elif is_guest or is_parent:
    print("Welcome, waiting rooms are available!")
