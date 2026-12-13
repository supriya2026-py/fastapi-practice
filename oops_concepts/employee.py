# Employee: Constructor takes name and salary. Add give_raise(percent) that increases the salary, and display()

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def give_raise(self, percent):
        self.salary = self.salary + (self.salary * percent / 100)
    def display(self):
        print("Name:", self.name)
        print("salary:", self.salary)
e1 = Employee("priya", 50000)
e1.give_raise(10)
e1.display()