from fastapi import APIRouter
from schemas.teacher import Teacher
from repositories.teacher import (
    add_teacher,
    get_teachers,
    update_teacher,
    delete_teacher
)

router = APIRouter(
    prefix="/teachers",
    tags=["Teachers"]
)


@router.post("")
def register_teacher(teacher: Teacher):
    add_teacher(
        teacher.name,
        teacher.email,
        teacher.department,
        teacher.phone,
        teacher.salary
    )

    return {
        "message": "Teacher registered successfully",
        "teacher": teacher
    }


@router.get("")
def list_teachers():
    return get_teachers()


@router.put("/{id}")
def edit_teacher(id: int, teacher: Teacher):
    update_teacher(
        id,
        teacher.name,
        teacher.email,
        teacher.department,
        teacher.phone,
        teacher.salary
    )

    return {"message": "Teacher updated successfully"}


@router.delete("")
def remove_teacher(teacher_id: int):
    delete_teacher(teacher_id)

    return {"message": "Teacher deleted successfully"}