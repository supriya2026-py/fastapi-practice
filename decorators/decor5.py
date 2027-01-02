#run 3 times decorator

def repeat_3_times(func):
    def wrapper():
        func()
        func()
        func()
    return wrapper

@repeat_3_times
def hello():
    print("Hello!")
hello()