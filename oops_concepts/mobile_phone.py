# Mobile phone:
# Attributes brand, battery=100. Add use(hours), which reduces the battery by 10 per hour without going below 0, and 
# charge(), which sets it back to 100.

class Mobile:
    def __init__(self, brand):
        self.brand = brand
        self.battery = 100
    def use(self, hours):
        self.battery = self.battery - (hours * 10)
        if self.battery < 0:
           self.battery = 0
        print("Battery left:", self.battery)
    def charge(self):
        self.battery = 100
        print("Phone Charged! Battery:", self.battery)
m = Mobile("Samsung")
m.use(3)  
m.use(8)   
m.charge() 

# 1st use ==>  self. battery = 100 - (3 * 10) = 70 
#now battery is 70
# 2nd use ==>  self.battery = 70 - (8 * 10) = -10
  # battery can never be -10! 
  # phone is dead at 0!

# so in code we wrote ==> if self.battery < 0:
#                         self. battery = 0: 