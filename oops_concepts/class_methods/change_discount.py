class Product:
    discount = 10

    @classmethod
    def change_discount(cls, new_discount):
        cls.discount = new_discount

print("Old Discount:", Product.discount)
Product.change_discount(20)
print("New Discount:", Product.discount)