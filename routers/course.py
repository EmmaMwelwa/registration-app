from fastapi import APIRouter
from schemas.course import Course
from repositories.course import (
    add_course,
    get_courses,
    update_course,
    delete_course
)

router = APIRouter(
    prefix="/courses",
    tags=["Courses"]
)


@router.post("")
def register_course(course: Course):
    add_course(
        course.course_code,
        course.course_name,
        course.credits,
        course.semester,
        course.teacher_id
    )

    return {
        "message": "Course registered successfully",
        "course": course
    }


@router.get("")
def list_courses():
    return get_courses()


@router.put("")
def edit_course(id: int, course: Course):
    update_course(
        id,
        course.course_code,
        course.course_name,
        course.credits,
        course.semester,
        course.teacher_id
    )

    return {"message": "Course updated successfully"}


@router.delete("")
def remove_course(course_id: int):
    delete_course(course_id)

    return {"message": "Course deleted successfully"}