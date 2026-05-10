''' CLASS 
(1) What is class
(2) ordinary & static properties
(3) special & magic methods
'''
print("======= What is class ========")
# Class --> blueprint for object creation
# structure --> state , constructor, method


class Person():
    # state
    message = "static state property"

    # constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age

        # method
        def introduce(self):
            print(f"{self.name} says: how do you do ?")

    def say_age(self):
        print(f"{self.name} says i am {self.age}!")

        @classmethod
        def explain(cls):
            print("static method property ececuted!")


person1 = Person("Justin", 25)
person2 = Person("Mathew", 28)
person3 = Person("Nick", 34)

# ordinary state
print("person1.name:", person1.name)
print("person2.name:", person2.name)
print("person3.name:", person3.name)


print("======= Special / magic methods ========")


class Car():
    # state
    description = " this clas makes cars !"

    # constructor
    def __new__(cls, *args):
        print("*===========*")
        return super().__new__(cls)

    def __init__(self, name, year):
        self.name = name
        self.year = year

   # method
    def start_engine(self):
        print(f"the {self.name} started engine")

    def stop_engine(self):
        print(f"the {self.name} stoped engine")

    def __str__(self):
        return f"{self.name} was produced in {self.year} year!"

    def __call__(self):
        print("Object called as a function")
        return True


my_car = Car("Ferrari", 2025)
my_car.start_engine()
my_car.stop_engine()

print("*===========*")
your_car = Car("Tayota", 2026)
print(your_car)
response = your_car()  # CALL
print("response:", response)
