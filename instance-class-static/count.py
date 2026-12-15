class Pen:
    count = 0  # Class variable

    def __init__(self, color):
        self.color = color
        Pen.count += 1

p1 = Pen("Blue")
p2 = Pen("Red")
p3 = Pen("Black")
print(Pen.count)  