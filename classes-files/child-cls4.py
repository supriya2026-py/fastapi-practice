class Animal:
    def eat(self):
        print("Animal eats")

class Dog(Animal):  # Dog is Child of Animal
    def bark(self):
        print("Dog barks")

d = Dog()
d.eat()   # From Parent
d.bark()  # Own