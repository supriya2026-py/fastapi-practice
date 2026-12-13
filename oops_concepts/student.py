#class and objest simplest

class Student:                                  # class is a blueprint,  student is name of blueprint
    def __init__(self, name):                   #__init__ is a constructor , runs automatically , self means a particular object
        self.name = name                        # instance variable , a particular object

    def say_hi(self):                           #defining a function
        print("Hi, I am", self.name)            #self.name =inside my own name box

s1 = Student("Priya")
s1.say_hi()

s2 = Student("raj")
s2.say_hi()