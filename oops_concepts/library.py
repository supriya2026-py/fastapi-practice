# Library book: 
# Attributes title, author, is_issued=False. Add issue() and return_book() that refuse invalid actions 
# (like issuing an already issued book).

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_issued = False
    def issue(self):
        if self.is_issued == True:
            print("Sorry! Book is already issued!")
        else:
            self.is_issued = True
            print("Book issued:", self.title)
    def return_book(self):
        if self.is_issued == False:
            print("Book was not issued! Cannot return!")
        else:
            self.is_issued = False
            print("Book returned:", self.title)

b = Book("Harry Potter", "J.K. Rowling")
b.issue()                          # Book issued
b.issue()                            # Sorry! Already issued
b.return_book()                   # Book returned
b.return_book()                        # Cannot return