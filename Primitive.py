print("======= Numbers =========")
# in JAVA variables are name of storage location;
# in Python, variables are named reference;

count = 100
count_type = type(count)
print(f"the count: {count} and type : {type}")

result1 = count.bit_count()  # method
result2 = count.numerator  # state
print(result1, result2)
