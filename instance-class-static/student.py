class Student:
    count = 0

    def __init__(self, name):
        self.name = name
        Student.count += 1  # FIXED - Use Class name

# Testing
s1 = Student("Priya")
s2 = Student("Asha")
print(Student.count)  # 2 - Now it works!