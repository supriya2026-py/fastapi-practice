# This is like a simple API
def get_student(id):
    students = {1: "Priya", 2: "Rahul", 3: "Anu"}
    return students.get(id, "Not Found")

# Client is calling the API
print(get_student(1))  # Priya
print(get_student(2))  # Rahul