class Money:
    def __init__(self, amount):
        self.amount = amount
    def __add__(self, other):
        return Money(self.amount + other.amount)
    def __repr__(self):
        return f"Rs.{self.amount}"

m1 = Money(100)
m2 = Money(250)
print(m1 + m2)
print(m1 == m2)