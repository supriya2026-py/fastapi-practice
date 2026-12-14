class Student:
    def __init__(self, name):
        self.name = name

    # Instance Method
    def show(self):
        print("Name:", self.name)

s1 = Student("Priya")
s1.show()