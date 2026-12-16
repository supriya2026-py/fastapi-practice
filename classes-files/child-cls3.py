class GrandParent:
    def a(self):
        print("GrandParent")

class Parent(GrandParent):
    def b(self):
        print("Parent")

class Child(Parent):
    def c(self):
        print("Child")

obj = Child()
obj.a()
obj.b()
obj.c()