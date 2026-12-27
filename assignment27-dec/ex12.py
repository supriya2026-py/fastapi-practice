from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
app = FastAPI()
class Member(BaseModel):
    name: str = Field(min_length=2)
    age: int = Field(gt=17)
@app.exception_handler(RequestValidationError)
async def validation_handler(request: Request, exc: RequestValidationError):
    errors = [{"field": e["loc"][-1], "error": e["msg"]} for e in exc.errors()]
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        content={"message": "Incorrect request", "errors": errors},
    )
@app.post("/members")
def add_member(member: Member):
    return member
@app.get("/members/{member_id}")
def get_member(member_id: int):
    return {"id": member_id}
# Requests:
# (a) POST /members with {"name": "Asha", "age": 21}
# (b) POST /members with {"name": "A", "age": 15} – write the exact body this time.
# (c) GET /members/abc – does the custom handler run for this GET route? Write the exact body.
