# Parent Class
class Teacher:
    def teach(self):
        print("Teacher teaches")

# Child Class
class Student(Teacher):
    def learn(self):
        print("Student learns")

# Object of Child
s = Student()
s.teach()  # From Parent
s.learn()  # Own