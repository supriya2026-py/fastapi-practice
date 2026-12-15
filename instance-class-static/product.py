class Product:
    gst_percent = 18  # Class variable

    def __init__(self, name, price):
        self.name = name  # Instance variable
        self.price = price  # Instance variable

    def final_price(self):  # Instance method
        return self.price + (self.price * Product.gst_percent / 100)

    @classmethod
    def set_gst(cls, percent):  # Class method
        cls.gst_percent = percent

    @staticmethod
    def is_valid_price(price):  # Static method
        return price > 0

# Testing
p1 = Product("Laptop", 1000)
print(p1.final_price())  # 1180.0
print(Product.is_valid_price(1000))  # True
print(Product.is_valid_price(-10))  # False

Product.set_gst(28)
print(p1.final_price())  # 1280.0