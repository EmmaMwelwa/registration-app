from database import get_connection


def add_teacher(name, email, department, phone, salary):
    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO teachers
            (name, email, department, phone, salary)
            VALUES (?, ?, ?, ?, ?)
            """,
            (name, email, department, phone, salary)
        )


def get_teachers():
    with get_connection() as connection:
        return connection.execute(
            "SELECT * FROM teachers"
        ).fetchall()


def update_teacher(id, name, email, department, phone, salary):
    with get_connection() as connection:
        connection.execute(
            """
            UPDATE teachers
            SET
                name=?,
                email=?,
                department=?,
                phone=?,
                salary=?
            WHERE id=?
            """,
            (name, email, department, phone, salary, id)
        )


def delete_teacher(teacher_id):
    with get_connection() as connection:
        connection.execute(
            "DELETE FROM teachers WHERE id=?",
            (teacher_id)
        )