class Employee:
    def __init__(self, name):
        self.name = name
class Developer(Employee):
    pass

class Tester(Employee):
    pass

class Manager(Employee):
    pass

d1 = Developer("priya")
t1 = Tester("riya")
m1 = Manager("kiyara")

print(d1.name)
print(t1.name)
print(m1.name)
