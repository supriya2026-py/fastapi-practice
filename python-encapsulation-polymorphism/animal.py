class Dog:
    def sound(self):
        print("Bark Bark")

class Cat:
    def sound(self):
        print("Meow Meow")

class Cow:
    def sound(self):
        print("Moo Moo")

for animal in [Dog(), Cat(), Cow()]:
    animal.sound()