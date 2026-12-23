"""the code works but this is not polymorphism
class Dog:
    def sound(self):
        return "Bark"

class Cat:
    def sound(self):
        return "Meow"

def make_sound(animal):
    if isinstance(animal, Dog):
        print(animal.sound())
    elif isinstance(animal, Cat):
        print(animal.sound())

dog = Dog()
cat = Cat()

make_sound(dog)
make_sound(cat)
"""

class Animal:
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        return "Bark"

class Cat(Animal):
    def sound(self):
        return "Meow"

def make_sound(animal):
    print(animal.sound())


dog = Dog()
cat = Cat()

make_sound(dog)
make_sound(cat)