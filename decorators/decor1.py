# simple decorator

def my_decorator(func):                    #this is decorator function
    def wrapper():                         #inner function(all extra work will do here)
        print("before function")
        func()                              # this actualy calls original function
        print("after function")
    return wrapper                        #so hello becomes wrapper
@my_decorator                                #decorate the below function with my decorator
def hello():                                    # normal simple function
       print("hello priya!")
hello()                                     # it actually calls wrapper