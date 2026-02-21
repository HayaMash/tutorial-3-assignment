import sqlite3

# Connect to SQLite (in memory for testing)
conn = sqlite3.connect(':memory:')

# this is important because foreign keys are OFF by default in SQLite
conn.execute("PRAGMA foreign_keys = ON;")

cursor = conn.cursor()

# Helper function to inspect table contents
def print_table(cursor, table_name):
    cursor.execute(f"SELECT * FROM {table_name}")
    rows = cursor.fetchall()
    columns = [desc[0] for desc in cursor.description]

    print(f"\nTable: {table_name}")
    print(" | ".join(columns))
    print("-" * 30)

    for row in rows:
        print(" | ".join(str(value) for value in row))


# Create tables
cursor.execute("""
CREATE TABLE student (
    student_id INT PRIMARY KEY,
    name TEXT NOT NULL,
    age INT
)
""")


# Create tables
cursor.execute("""
CREATE TABLE registered_courses (
    student_id INT,
    course_id INT,
    PRIMARY KEY (student_id, course_id)
)
""")


# Create tables
cursor.execute("""
CREATE TABLE grades (
    student_id INT,
    courses_id INT,
    grade INT,
    PRIMARY KEY (student_id, courses_id)
)
""")


students = [
    (1, 'Alice', 20),
    (2, 'Bob', 22),
    (3, 'Charlie', 21),
    (4, 'Haya', 20),
    (5, 'Boudy', 23),
    (6, 'Yasmine', 24)
]


registered_courses = [
    (1, 201),
    (2, 340),
    (3, 350),
]


grades = [
    (1, 201, 80),
    (1, 340, 95),
    (1, 350, 70),

    (2, 340, 90),
    (2, 201, 85),

    (3, 350, 100),
    (3, 201, 60),
]




cursor.executemany("INSERT INTO student VALUES (?, ?, ?)", students)


cursor.executemany("INSERT INTO registered_courses VALUES (?, ?)", registered_courses)
cursor.executemany("INSERT INTO grades VALUES (?, ?, ?)", grades)

conn.commit()

print_table(cursor, "student")

# Example SELECT query
cursor.execute("SELECT * FROM student")
print("\nResult of: SELECT * FROM student")
for row in cursor.fetchall():
    print(row)



# 1) 
cursor.execute("""
SELECT g.student_id, g.courses_id, g.grade
FROM grades g
JOIN (
    SELECT student_id, MAX(grade) AS max_grade
    FROM grades
    GROUP BY student_id
) m
ON g.student_id = m.student_id AND g.grade = m.max_grade
""")
print("\nMaximum grade per student (student_id, courses_id, grade):")
for row in cursor.fetchall():
    print(row)

# 2) 
cursor.execute("""
SELECT student_id, AVG(grade) AS avg_grade
FROM grades
GROUP BY student_id
""")
print("\nAverage grade per student (student_id, avg_grade):")
for row in cursor.fetchall():
    print(row)

conn.close()
