class Student:
    school_name = "NPS School"
    
    def __init__(self, name):
        self.name = name
s1 = Student("priya")
s2 = Student("riya")

print(s1.school_name)
print(s2.school_name)

s1.school_name = "GPS School"

print(s1.school_name)
print(s2.school_name)
print(Student.school_name)