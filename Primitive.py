print("======= Numbers =========")
# in JAVA variables are name of storage location;
# in Python, variables are named reference;

count = 100
count_type = type(count)
print(f"the count: {count} and type : {type}")

result1 = count.bit_count()  # method
result2 = count.numerator  # state
print(result1, result2)

print("======= String =========")

# METHODS: upper(), lower(), title(), find(), replace();

course = "AI Python Fullstack"
result = type(course)
print(f"the type of course(1): {result}")

result = course.title()
print(f"the result (2): {result}")

result = course.upper()
print(f"the result (3): {result}")

result = course.replace("Python", "Mern")
print(f"the result (4): {result}")
print(course)

print("===== boolean ====")

# Functions > type() input() bool() int() str()

y = input("Give your value for y:")
print("y:", y)

result = y.isnumeric()
print(f" the input value isnumeric: {result}")

# TRUTHY VS FALSY value
# TRUTHY > true 100 -100 "MIT"
#  FALSY > false 0 "" None

test_falsy = ""
print("The Falsy:", bool(test_falsy))

test_truthys = "MIT"
print("The Falsy:", bool(test_truthys))
