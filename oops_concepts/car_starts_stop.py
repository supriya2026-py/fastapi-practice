

class Car:
    def __init__(self, brand):
        self.brand = brand
        self.speed = 0

    def start(self):
        print(self.brand, "Car Started!")

    def accelerate(self):
        self.speed = self.speed + 20
        print("Speed:", self.speed)

c = Car("BMW")
c.start()
c.accelerate()  
c.accelerate()  