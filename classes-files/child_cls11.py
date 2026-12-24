class Bank_account:
    interest_rate = 2

    def __init__(self, name):
        self.name = name

    def show(self):
        print(f"{self.name}")

    @classmethod
    def new_interest(cls, n_interest):
        cls.interest_rate = n_interest

s1 = Bank_account("shreya")
s1.show()
print(Bank_account.interest_rate)
Bank_account.new_interest(3)
print(Bank_account.interest_rate)