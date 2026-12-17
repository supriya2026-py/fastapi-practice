   
class Student:
    def __init__(self, marks):
        self.marks = marks

@property
def marks(self):
        return self._marks

@marks.setter
def marks(self, value):
        if 0 <= value <= 100:
            self._marks = value
        else:
            print("Invalid marks! Must be 0-100")
            self._marks = 0

s = Student(85)
print(s.marks)
s2 = Student(150)
print(s2.marks)