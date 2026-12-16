class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def details(self):
        print(f"{self.name} - {self.salary}")


class Developer(Employee):
    pass


rahul = Developer("Rahul", 50000)
rahul.details()