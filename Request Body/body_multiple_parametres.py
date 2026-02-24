from typing import Annotated, Literal
from fastapi import FastAPI, Query, Path, Body
from pydantic import AfterValidator, BaseModel

#BODYMULTIPLEPARAMETRES

app = FastAPI()

class Student(BaseModel): 
    name: str 
    age: int

class Grade(BaseModel): 
    subject: str
    score: float

@app.put("/students/{student_id}")
def addStudent(student_id: Annotated[int, Path(title="ID of the student", ge=0, le=50)],
               student: Student,
               grade: Grade ,
               effort_level: Annotated[str, Body(title="Effort level of the student")],
               notify_parent: bool = False):
    return f"{student.name} was created"