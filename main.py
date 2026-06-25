
from fastapi import FastAPI
from pydantic import BaseModel
from database import (
    create_table,
    add_student,
    get_students,
    add_teacher,
    get_teachers,
    add_course,
    get_courses,
    update_student,
    delete_student,
    update_teacher,
    delete_teacher,
    update_course,
    delete_course
)

app = FastAPI()
create_table()

@app.get("/")
def home():
    return {"message": "Welcome to my API server"}



#type hinting
class Student(BaseModel):
    name: str
    age: int
    email: str
    country: str
    id_number: str

class Teacher(BaseModel):
    name: str
    email: str
    department: str
    phone: str
    salary: float   

class Course(BaseModel):
    course_code: str
    course_name: str
    credits: int
    semester: str
    teacher_id: int 

students=[]
@app.post("/students")
def register_student(student: Student):
    add_student(student.name, student.age, student.email, student.country, student.id_number)   
    return {"message": "Student registered successfully", "student": student}


@app.get("/students")
def list_students():
    students = get_students()
    return students

@app.put("/students/{id}")
def edit_student(id: int, student: Student):

    update_student(
        id,
        student.name,
        student.age,
        student.email,
        student.country,
        student.id_number
    )

    return {"message": "Student updated"}

@app.delete("/students/{id}")
def remove_student(id: int):

    delete_student(id)

    return {"message": "Student deleted"}

@app.post("/teachers")
def register_teacher(teacher: Teacher):

    add_teacher(
        teacher.name,
        teacher.email,
        teacher.department,
        teacher.phone,
        teacher.salary
    )

    return {
        "message": "Teacher added",
        "teacher": teacher
    }

@app.get("/teachers")
def list_teachers():
    return get_teachers()

@app.put("/teachers/{id}")
def edit_teacher(id: int, teacher: Teacher):

    update_teacher(
        id,
        teacher.name,
        teacher.email,
        teacher.department,
        teacher.phone,
        teacher.salary
    )

    return {"message": "Teacher updated"}

@app.delete("/teachers/{id}")
def remove_teacher(id: int):

    delete_teacher(id)

    return {"message": "Teacher deleted"}

@app.post("/courses")
def register_course(course: Course):

    add_course(
        course.course_code,
        course.course_name,
        course.credits,
        course.semester,
        course.teacher_id
    )

    return {
        "message": "Course added",
        "course": course
    }

@app.get("/courses")
def list_courses():
    return get_courses()

@app.put("/courses/{id}")
def edit_course(id: int, course: Course):

    update_course(
        id,
        course.course_code,
        course.course_name,
        course.credits,
        course.semester,
        course.teacher_id
    )

    return {"message": "Course updated"}

@app.delete("/courses/{id}")
def remove_course(id: int):

    delete_course(id)

    return {"message": "Course deleted"}
