import sqlite3

#Database:
conn = sqlite3.connect("university.db")
conn.execute("PRAGMA foreign_keys = ON")
cursor = conn.cursor()

#Tables:
cursor.execute("""
CREATE TABLE IF NOT EXISTS student(
    studentID INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER
)
""")
cursor.execute("""
CREATE TABLE IF NOT EXISTS registered_courses(
    studentID INTEGER,
    courseID TEXT,
    FOREIGN KEY(studentID) REFERENCES student(studentID)
)
""")
cursor.execute("""
CREATE TABLE IF NOT EXISTS grades(
    studentID INTEGER,
    courseID TEXT,
    grade REAL,
    FOREIGN KEY(studentID) REFERENCES student(studentID)
)
""")

#Data:
cursor.execute("INSERT OR IGNORE INTO student VALUES (10, 'Sara', 20)")
cursor.execute("INSERT OR IGNORE INTO student VALUES (20, 'Maya', 23)")
cursor.execute("INSERT INTO registered_courses VALUES (10, 'EECE320')")
cursor.execute("INSERT INTO registered_courses VALUES (20, 'EECE320')")
cursor.execute("INSERT INTO registered_courses VALUES (20, 'EECE340')")
cursor.execute("INSERT INTO grades VALUES (10, 'EECE320', 80)")
cursor.execute("INSERT INTO grades VALUES (20, 'EECE320', 90)")
cursor.execute("INSERT INTO grades VALUES (20, 'EECE340', 75)")

conn.commit()

#Maximum grade
cursor.execute("""
SELECT g.studentID, g.courseID, g.grade
FROM grades g
WHERE g.grade = (
               SELECT MAX(grade)
               FROM grades
               WHERE studentID = g.studentID
            )
""")

print("Maximum grade per student:")
for row in cursor.fetchall():
    print(row)

#Average grade
student_id = 20

cursor.execute("""
SELECT AVG(grade)
FROM grades
WHERE studentID = ?
""", (student_id,))

average = cursor.fetchone()[0]
print(f"Average grade of student {student_id}: {average}")