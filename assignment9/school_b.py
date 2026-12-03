import sqlite3 

def add_student(cursor, name, age, major):
    try: 
        cursor.execute(
            "INSERT INTO Students (name, age, major) VALUES ( ? , ? , ?)",
            (name, age , major)
        )
        print(f"{name} added successfully!")

    except sqlite3.IntegrityError: 
        print(f"{name} is already in the database.")

def add_course(cursor, name, instructor):
    try: 
        cursor.execute(
            "INSERT INTO Courses (course_name, instructor_name) VALUES (?, ?)",
            (name, instructor)
        )
        print(f"{name} added successfully!")

    except sqlite3.IntegrityError:
        print(f"{name} is already in the database.")

def enroll_student(cursor, student, course):
    cursor.execute(
        "SELECT student_id FROM Students WHERE name = ?",
        (student,)
    )

    result = cursor.fetchone()

    if result is None:
        print(f"Student {student} was not found.")
        return

    student_id = result[0]
    print(f"Found {student}, ID: {student_id}")

    cursor.execute(
        "SELECT course_id FROM Courses WHERE course_name = ?",
        (course,)
    )

    course_result = cursor.fetchone()

    if course_result is None:
        print(f"Course {course} was not found.")
        return

    course_id = course_result[0]
    print(f"Found {course}, ID: {course_id}")

    cursor.execute(
        "SELECT * FROM Enrollments WHERE student_id = ? AND course_id = ?",
        (student_id, course_id)
    )

    existing_enrollment = cursor.fetchone()

    if existing_enrollment:
        print(f"{student} is already enrolled in {course}.")
        return

    cursor.execute(
        "INSERT INTO Enrollments (student_id, course_id) VALUES (?, ?)",
        (student_id, course_id)
    )

    print(f"{student} successfully enrolled in {course}!")

with sqlite3.connect("../db/school.db") as conn:
    conn.execute("PRAGMA foreign_keys = 1")
    cursor = conn.cursor()

    add_student(cursor, "Jasmine", 20, "Computer Science")
    add_student(cursor, "Pratik", 22, "History")
    add_student(cursor, "Carlos", 19, "Biology")

    add_course(cursor, "Math 101", "Dr. Sanchez")
    add_course(cursor, "English 101", "Ms. Jones")
    add_course(cursor, "Chemistry 101", "Dr. Lee")
    conn.commit()

    cursor.execute(
        "SELECT student_id FROM Students WHERE name = ?",
        ("Jasmine",)
    )

    result = cursor.fetchone()
    print("Jasmine's student ID:", result)

    cursor.execute(
        "SELECT course_id FROM Courses WHERE course_name = ?",
        ("Math 101",)
    )

    course_result = cursor.fetchone()
    print("Math 101 course ID:", course_result)

    student_id = result[0]
    course_id = course_result[0]

    cursor.execute(
        "SELECT * FROM Enrollments WHERE student_id = ? AND course_id = ?", 
        (student_id, course_id)
    )

    existing_enrollment = cursor.fetchone()

    if existing_enrollment:
        print("Jasmine is already enrolled in Math 101.")
    else: 
        print("Jasmine is not enrolled in Math 101 yet.")

    # cursor.execute(
    #     "INSERT INTO Enrollments (student_id, course_id) VALUES (?, ?)",
    #     (student_id, course_id)
    # )

    cursor.execute("SELECT * FROM Enrollments")

    enrollments = cursor.fetchall()

    for enrollment in enrollments:
        print(enrollment)

    conn.commit()

    enroll_student(cursor, "Carlos", "English 101")

    cursor.execute("""
        SELECT s.name, e.course_id
        FROM Students AS s 
        LEFT JOIN Enrollments AS e 
            ON s.student_id = e.student_id
    """)

    results = cursor.fetchall()

    for row in results:
        print(row)

    # print("Jasmine enrolled in Math 101")

    cursor.execute(
        "UPDATE Students SET major = ? WHERE name = ?",
        ("Environmental Science", "Carlos")
    )

    conn.commit()
    print("Carlos's major updated!")

    cursor.execute(
        "SELECT name, major FROM Students WHERE name = ?",
        ("Carlos",)
    )

    result = cursor.fetchone()
    print("Updated student:", result)

    # add_student(cursor, "Test Student", 25, "Undecided")

    cursor.execute(
        "DELETE FROM Students WHERE name = ?",
        ("Test Student",)
    )

    print("Records deleted:", cursor.rowcount)

    conn.commit()

conn.close()

