class Stack:
    def __init__(self):
        self.items = []
    def push(self, x):
        self.items.append(x)
    def pop(self):
        return self.items.pop()
    def show(self):
        print(self.items)

s = Stack()
s.push(10)
s.push(20)
s.pop()
s.show()