# from fastapi import FastAPI
# from pydantic import BaseModel, Field

# app = FastAPI()


# class Book(BaseModel):
#     title: str = Field(min_length=2, max_length=40)
#     price: float = Field(gt=0)
#     copies: int = Field(default=1, ge=1, le=10)


# @app.post("/books")
# def add_book(book: Book):
#     return book
# Requests (JSON body):

# (a) POST /books with {"title": "Sapiens", "price": 499}
# (b) POST /books with {"title": "S", "price": 0}
# (c) POST /books with {"title": "Sapiens", "price": 250.5, "copies": 10}
# (d) POST /books with {"title": "Sapiens", "price": 250.5, "copies": 11}



from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()


class Book(BaseModel):
    title: str = Field(min_length=2, max_length=40)
    price: float = Field(gt=0)
    copies: int = Field(default=1, ge=1, le=10)


@app.post("/books")
def add_book(book: Book):
    return book