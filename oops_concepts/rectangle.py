# Rectangle: Constructor takes length and width. Add methods area() and perimeter() that return values.

class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):                         # find area
        return self.length * self.width      # area = l * w

    def perimeter(self):                             # find perimeter
        return 2 * (self.length + self.width)    # perimeter = l + w

r = Rectangle(10, 5)                        # r is the object
print("Area:", r.area())                    # call the methods and print answers
print("Perimeter:", r.perimeter())  

 
