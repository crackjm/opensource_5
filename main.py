from fastapi import FastAPI
from pydantic import BaseModel
import json
import os

app = FastAPI()
FILE_NAME = "courses.json"

class Course(BaseModel):
    course_name: str
    year: str
    semester: str
    grade: str

def read_courses():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        return json.load(f)

def write_courses(data):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

@app.get("/courses")
def get_courses():
    return read_courses()

@app.post("/courses")
def add_course(course: Course):
    courses = read_courses()
    courses.append(course.model_dump())
    write_courses(courses)
    return {"message": "Course added successfully", "course": course}