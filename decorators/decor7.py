#uppercase decorator


def make_upper(func):
    def wrapper():
        result = func()
        return result.upper()
    return wrapper

@make_upper
def say_name():
    return "priya"
print(say_name())