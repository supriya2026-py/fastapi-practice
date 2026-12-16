# Parent Class
class Person:
    def __init__(self, name):
        self.name = name

    def show_name(self):
        print("Name:", self.name)

# Child Class
class Student(Person):
    def __init__(self, name, roll_no):
        super().__init__(name)
        self.roll_no = roll_no

    def show_roll(self):
        print("Roll No:", self.roll_no)

# Object
s1 = Student("Anvita", 101)
s1.show_name()  # From Parent
s1.show_roll()  # From Child