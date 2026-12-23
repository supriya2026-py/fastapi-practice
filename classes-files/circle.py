class Circle:
    def __init__(self, radius, pi):
        self.radius = radius
        self.pi = pi
    def area(self):
        return self.pi * self.radius ** 2
    def circumference(self):
        return 2 * self.pi * self.radius
s1 = Circle(3, 3.14)
print(s1.area())
print(s1.circumference())