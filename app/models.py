import sqlite3


def get_db(database):
    connection = sqlite3.connect(database)
    connection.row_factory = sqlite3.Row
    return connection


def init_db(database):
    connection = get_db(database)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            registration_number TEXT NOT NULL UNIQUE,
            department TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def add_student(database, name, email, registration_number, department):
    connection = get_db(database)

    connection.execute("""
        INSERT INTO students
        (name, email, registration_number, department)
        VALUES (?, ?, ?, ?)
    """, (name, email, registration_number, department))

    connection.commit()
    connection.close()


def get_students(database):
    connection = get_db(database)

    students = connection.execute(
        "SELECT * FROM students ORDER BY id DESC"
    ).fetchall()

    connection.close()

    return students


def get_student(database, student_id):
    connection = get_db(database)

    student = connection.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    ).fetchone()

    connection.close()

    return student


def update_student(database, student_id, name, email,
                   registration_number, department):

    connection = get_db(database)

    connection.execute("""
        UPDATE students
        SET name = ?,
            email = ?,
            registration_number = ?,
            department = ?
        WHERE id = ?
    """, (name, email, registration_number, department, student_id))

    connection.commit()
    connection.close()


def delete_student(database, student_id):
    connection = get_db(database)

    connection.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    connection.commit()
    connection.close()