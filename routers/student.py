from fastapi import APIRouter
from schemas.student import Student
from repositories.student import (
    add_student,
    get_students,
    update_student,
    delete_student
)


router = APIRouter(prefix = "/students", tags=["students"])

@router.get("")
def list_students():
    students= get_students()
    return students

@router.post("")
def register_student(student:Student):
    add_student(student.name, student.age, student.email, student.country, student.id_number)
    return {"message": "Student registered successfully","student":Student}

@router.put("")
def update_existing_student(student_id: int, student: Student):
    update_student(student_id, student.name, student.age, student.email, student.country, student.id_number)
    return {"message": "Student updated successfully"}

@router.delete("")
def delete_existing_student(student_id: int):
    delete_student(student_id)
    return {"message":f"Student with ID {student_id} deleted successfully"}