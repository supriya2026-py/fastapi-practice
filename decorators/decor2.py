#decorator with arguments

def my_decorator(func):
    def wrapper(a, b):
        print("Adding numbers...")
        func(a, b)
        print("Done!")
    return wrapper
@my_decorator
def add(a, b):
    print(a + b)

add(5, 10)