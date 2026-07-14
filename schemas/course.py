from pydantic import BaseModel


class Course(BaseModel):
    course_code: str
    course_name: str
    credits: int
    semester: str
    teacher_id: int