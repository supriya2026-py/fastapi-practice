# Question 10 --- The exception handler crashes
from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
app = FastAPI()
class Member(BaseModel):
    name: str = Field(min_length=2)
@app.exception_handler(RequestValidationError)
async def validation_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        content={"message": "Incorrect request", "errors": exc.errors()},
    )
@app.post("/members")
def add_member(member: Member):
    
    return member
# POST /members with {"name": "A"} should return 422 with the list of errors. Find the exact error in the terminal.

