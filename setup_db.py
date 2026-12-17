import sqlite3

conn = sqlite3.connect("college.db")
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS students")
cur.execute("""CREATE TABLE students (
    id INTEGER PRIMARY KEY, name TEXT, branch TEXT, attendance REAL)""")

cur.executemany("INSERT INTO students VALUES (?, ?, ?, ?)", [
    (1, "Ravi", "AIML", 82), (2, "Sneha", "CSE", 68),
    (3, "Kiran", "AIML", 74), (4, "Divya", "ECE", 91),
    (5, "Arjun", "CSE", 55),
])
conn.commit()

for row in cur.execute("SELECT * FROM students WHERE attendance < 75"):
    print(row)
conn.close()