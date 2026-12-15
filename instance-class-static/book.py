class Book:
    count = 0  # Class variable to count objects

    def __init__(self, title, author):
        self.title = title
        self.author = author
        Book.count += 1

    @classmethod
    def from_dict(cls, data):  # Class method
        return cls(data['title'], data['author'])

# Testing
b1 = Book("Python", "Guido")
b2 = Book.from_dict({'title': 'Java', 'author': 'James'})
print(Book.count)  # 2
print(b2.title)  # Java