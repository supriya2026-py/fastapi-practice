class Temperature:

    @staticmethod
    def c_to_f(c):  # Static method
        return (c * 9/5) + 32

    @staticmethod
    def f_to_c(f):  # Static method
        return (f - 32) * 5/9

# Testing
print(Temperature.c_to_f(0))    # 32.0
print(Temperature.f_to_c(32))  # 0.0
print(Temperature.c_to_f(100)) # 212.0