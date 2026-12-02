from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    name:str
    age:int

students = []

@app.get("/")
def home():
    return ["ricky's homw"]

@app.get("/college")
def college():
    return ["students"]

@app.post("/students")
def create_student(student:Student):
    students.append(Student)
    return students

@app.get("/students")
def get_students():
    return students

@app.put("/students/{index}")
def update_students(index:int,name:str):
    students[index] = name
    return students


@app.delete("/students/{index}")
def delete_students(index:int):
    if index >= len(students):
        raise HTTPException(status_code=404,detail="Student not found")
    students.pop(index)
    return students