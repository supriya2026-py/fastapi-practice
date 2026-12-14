class Employee:
    company = "TCS"

    def __init__(self, name):
        self.name = name

    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company

    def show(self):
        print(self.name, "works in", Employee.company)

e = Employee("Ravi")
e.show()
Employee.change_company("Infosys")
e.show()