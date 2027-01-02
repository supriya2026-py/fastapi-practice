#real use- login check

def login_required(func):
   def wrapper():
      print("Checking login...")
      print("Login Ok!")
      func()
   return wrapper
@login_required
def show_profile():
      print("Showing Profile")
show_profile()


#login check decorator
def login_required(func):
    def wrapper():
        user_logged_in = True
        if user_logged_in:
            func()
        else:
            print("Please Login First")
    return wrapper

@login_required
def show_dashboard():
    print("Welcome to Dashboard")

show_dashboard()