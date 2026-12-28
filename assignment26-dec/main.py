# from fastapi import FastAPI

# app = FastAPI()
# @app.get("/books/popular")
# def get_popular_books():
#     return ["Sapiens", "The Hobbit"]
# @app.get("/books/{title}")
# def get_book_by_title(title: str):
#     return {"searching_for": title}
# # GET /books/popular should return the list of popular books.


# Question 2 --- Path parameter name does not match
# from fastapi import FastAPI

# app = FastAPI()

# books = {1: "Sapiens", 2: "The Hobbit"}


# @app.get("/books/{book_id}")
# def get_book(book_id: int):
#     return {"id": book_id, "title": books[book_id]}

# GET /books/1 should return {"id": 1, "title": "Sapiens"}.


# Question 3 --- Wrong page of results
# from fastapi import FastAPI
# app = FastAPI()
# books = ["A", "B", "C", "D", "E", "F", "G"]
# @app.get("/books")
# def get_books(page: int = 1, limit: int = 3):
#     start = (page - 1) * limit
#     end = start + limit
#     return books[start:end]
# # GET /books?page=1 should return ["A", "B", "C"].


# Question 4 --- 500 error while filtering
# from fastapi import FastAPI
# app = FastAPI()
# products = [
#     {"id": 1, "name": "Pen", "price": 20},
#     {"id": 2, "name": "Bag", "price": 900},
# ]
# @app.get("/products")
# def get_products(max_price: float | None = None):
#     result = products
#     if max_price is not None:
#         result = [p for p in products if p["price"] <= max_price]
#     return result
# # GET /products?max_price=100 should return only the pen. Find the exact Python error in the terminal.



# Question 5 --- Saving data to a file fails
import json

books = [{"id": 1, "title": "Sapiens"}]

with open("books.json", "w") as file:
    json.dump(books, file)

with open("books.json") as file:
    print(json.load(file))

 
# The program should save the list into books.json and print it back.

# Question 6 --- The lookup returns the wrong thing
from fastapi import FastAPI
app = FastAPI()
products = [
    {"id": 1, "name": "Pen", "price": 20},
    {"id": 2, "name": "Bag", "price": 900},
]
@app.get("/products/{product_id}")
def get_product(product_id: int):
    for p in products:
        if p["id"] == product_id:
            return p
# GET /products/2 should return the full product. Also, what does GET /products/2 return now, and what should it return?






