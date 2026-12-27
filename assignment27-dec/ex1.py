# question 1 = from fastapi import FastAPI

# app = FastAPI()


# @app.get("/users/{username}")
# def get_user(username: str):
#     return {"user": username}


# @app.get("/users/me")
# def get_me():
#     return {"user": "the logged-in user"}

# Requests:

# (a) GET /users/asha
# (b) GET /users/me


# answer =

from fastapi import FastAPI

app = FastAPI()

@app.get("/users/{me}")
def get_user(me: str):
    return {"user": me}

@app.get("/users/{username}")
def get_username():
    return {"user": "the logged-in user"}
