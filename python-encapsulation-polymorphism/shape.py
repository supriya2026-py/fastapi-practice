class Circle:
    def area(self):
        return 3.14 * 5 * 5

class Rectangle:
    def area(self):
        return 4 * 6

for shape in [Circle(), Rectangle()]:
    print(shape.area())