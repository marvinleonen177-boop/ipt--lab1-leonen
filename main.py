from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

# Data Model
class Student(BaseModel):
    id: int
    name: str
    course: strUV
    
    year: int

# Root endpoint
@app.get("/")
def read_root():
    return {"message": "Hello from FastAPI!!!"}

# About endpoint
@app.get("/about")
def about():
    return {"student": "Marvin Leonen", "course": "BSIT 3A"}

# Path parameter
@app.get("/hello/{name}")
def say_hello(name: str):
    return {"message": f"Hello, {name}!"}

# NEW: POST Request - Create Student
@app.post("/students/")
def create_student(student: Student):
    return {
        "message": "Student added successfully!",
        "received_data": student
    }

