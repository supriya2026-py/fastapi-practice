# Parent Class
class Person:
    def __init__(self, name):
        self.name = name

# Child Class - takes everything from Parent
class Student(Person):
    def __init__(self, name, roll_no):
        super().__init__(name)  # Take name from Parent
        self.roll_no = roll_no

s1 = Student("Anvita", 101)
print(s1.name)     # Anvita - from Parent
print(s1.roll_no)  # 101 - own