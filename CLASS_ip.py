''' Class deep diving
(1) INCAPSULATION
(2) INHERITANCE
(3) POLIMORPHISM
'''

print("======INHERITANCE======")
# Parent --> child
# Parent provides only public and private state and method to children


class Animal:  # parent
    description = "This class is parents of animals"

    # constructor
    def __init__(self, voice):
        self._status = "Animal is alive"
        self.voice = voice

    # method
    def make_voice(self):
        print(f"The animal can make voice: {self.voice}")


class Dog(Animal):  # child
    def __init__(self, name, sound, voice):
        self.name = name
        self.sound = sound
        super().__init__(voice)

    def introduce(self):
        print(f"{self.name} says: {self.sound}-{self.sound}")

    def protect(self):
        print("Yes, I can protect you")

    def make_voice(self):
        print(f"{self.name} says: {self.sound}")


class Cat(Animal):  # child
    def __init__(self, name, sound, voice):
        self.name = name
        self.sound = sound
        super().__init__(voice)

    def introduce(self):
        print(f"{self.name} says: {self.sound}-{self.sound}")

    def make_voice(self):
        print(f"{self.name} says: {self.sound}")

    def play(self):
        print("Yes, I can play with you")


class Fish(Animal):  # child
    def __init__(self, name, sound, voice):
        self.name = name
        self.sound = sound
        super().__init__(voice)

    def introduce(self):
        print(f"{self.name} says: {self.sound}-{self.sound}")

    def make_voice(self):
        print(f"{self.name} says: {self.sound}")

    def swim(self):
        print("Yes, I can swim")


dog = Dog("Rex", "wauf", True)
cat = Cat("Tom", "myeov", True)
fish = Fish("Nemo", "zzzz", False)

dog.introduce()
cat.introduce()
fish.introduce()

print("==============")
dog.make_voice()
cat.make_voice()
fish.make_voice()


print("==============")
print(Animal.description)
print(Dog.description)

print(dog.voice, cat.voice, fish.voice)
print("dogstatus:", dog._status)
print("catstatus:", cat._status)
print("fishstatus:", fish._status)


print("======= POLIMORPHISM =======")


print("==============")
dog.make_voice()
cat.make_voice()
fish.make_voice()


print("==============")

# fish -->Fish --> Animal --> object parent tree object by default parent of all classes in python
a = isinstance(fish, Fish)
b = isinstance(fish, Animal)
c = isinstance(fish, Dog)
d = isinstance(fish, object)
result = a and b and not c and d
print("result:", result)


# Fish --> Animal --> object
data1 = issubclass(Fish, Animal)
data2 = issubclass(Fish, object)
print("data:", data1, data2)
