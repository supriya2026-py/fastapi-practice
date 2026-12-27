# question 2 = from fastapi import FastAPI

# app = FastAPI()

# books = ["Wings of Fire", "The Alchemist"]


# @app.get("/books")
# def get_books():
#     return books
# Requests:

# (a) GET /books
# (b) POST /books
# (c) GET /book



# answer =

from fastapi import FastAPI

app = FastAPI()


books = ["Wings of Fire", "The Alchemist"]

@app.post("/books")
def post_books():
    return books