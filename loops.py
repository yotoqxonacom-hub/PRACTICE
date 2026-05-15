'''LOOPS
(1) for loop
(2) break / else
(3) while loop
'''
print("===== (1) for loop =====")
# Iterable objects --> str, dict, tuple, list, ramge, map, filter

text = "MIT"
nums = [20, 30, 40, 50]
car_obj = dict(brand="Toyota", year=2020)
range_obj = range(5)  # range(start, stop, step) --> default start=0, step=1

for letter in text:
    print(f"the letter: {letter}")
print("==========")
for num in nums:
    print(f"the number: {num}")
print("==========")
for key in car_obj:
    print(f"the key: {key}, => the value: {car_obj.get(key)}")
print("==========")
for i in range_obj:
    print(f"the number in range: {i}")


print("===== (2) break / else =====")
# break --> exit the loop

for x in range(1, 20, 5):
    print(f"the number x: {x}")
    if x > 10:
        print(f"the number {x} is greater than 10, break the loop")
        break
else:
    print("Executed successfully without break")

print("===== (3) while loop =====")
# while loop --> execute a block of code as long as a condition is true

numb = 40
while numb > 0:
    numb -= 10
    print(f"the number equals: {numb}")

    print("==========")

count = 0
while True:
    count += 1
    x = int(input("Find the number:"))
    if x == 41:
        print(f"Congratulations! You found the number in {count} attempts.")
        break
    else:
        print("Please try again!")
