''' Class deep diving
(1) INCAPSULATION
(2) INHERITANCE
(3) POLIMORPHISM
'''

print("======INHERITANCE======")
# Parent --> child


class Animal:  # parent
    description = "This class is parents of animals"

    # constructor
    def __init__(self, voice):
        self.status = "Animal is alive"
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


class Cat(Animal):  # child
    def __init__(self, name, sound, voice):
        self.name = name
        self.sound = sound
        super().__init__(voice)

    def introduce(self):
        print(f"{self.name} says: {self.sound}-{self.sound}")

    def play(self):
        print("Yes, I can play with you")


class Fish(Animal):  # child
    def __init__(self, name, sound, voice):
        self.name = name
        self.sound = sound
        super().__init__(voice)

    def introduce(self):
        print(f"{self.name} says: {self.sound}-{self.sound}")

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
print("dogstatus:", dog.status)
print("catstatus:", cat.status)
print("fishstatus:", fish.status)
