class Bank:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount): # Instance Method
        self.balance += amount

    def show(self): # Instance Method
        print("Balance:", self.balance)

b = Bank(1000)
b.deposit(500)
b.show()