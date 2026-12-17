class BankAccount:
    def __init__(self):
        self.__balance = 1000

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Balance:", self.__balance)
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Balance:", self.__balance)
        else:
            print("Not enough balance")
acc = BankAccount()
acc.deposit(500)
acc.withdraw(200)