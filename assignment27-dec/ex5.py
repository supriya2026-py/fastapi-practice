# from fastapi import FastAPI

# app = FastAPI()

# items = [1, 2, 3, 4, 5, 6, 7]


# @app.get("/items")
# def get_items(page: int = 1, limit: int = 3):
#     start = (page - 1) * limit
#     end = start + limit
#     return items[start:end]
# Requests:

# (a) GET /items
# (b) GET /items?page=3
# (c) GET /items?page=2&limit=5
# (d) GET /items?page=4



from fastapi import FastAPI

app = FastAPI()

items = [1, 2, 3, 4, 5, 6, 7]


@app.get("/items")
def get_items(page: int = 1, limit: int = 3):
    start = (page - 1) * limit
    end = start + limit
    return items[start:end]