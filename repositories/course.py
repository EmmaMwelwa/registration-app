from database import get_connection


def add_course(course_code, course_name, credits, semester, teacher_id):
    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO courses
            (course_code, course_name, credits, semester, teacher_id)
            VALUES (?, ?, ?, ?, ?)
            """,
            (course_code, course_name, credits, semester, teacher_id)
        )


def get_courses():
    with get_connection() as connection:
        return connection.execute(
            "SELECT * FROM courses"
        ).fetchall()


def update_course(id, course_code, course_name, credits, semester, teacher_id):
    with get_connection() as connection:
        connection.execute(
            """
            UPDATE courses
            SET
                course_code=?,
                course_name=?,
                credits=?,
                semester=?,
                teacher_id=?
            WHERE id=?
            """,
            (course_code, course_name, credits, semester, teacher_id, id)
        )


def delete_course(course_id):
    with get_connection() as connection:
        connection.execute(
            "DELETE FROM courses WHERE id=?",
            (course_id)
        )