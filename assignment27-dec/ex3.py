# from fastapi import FastAPI

# app = FastAPI()


# @app.get("/search")
# def search(q: str):
#     return {"searching_for": q}

# Requests:

# (a) GET /search?q=fastapi
# (b) GET /search
# (c) GET /search?q=

from fastapi import FastAPI

app = FastAPI()


@app.get("/search")
def search(q: str):
    return {"searching_for": q}