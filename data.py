import sqlite3

conn = sqlite3.connect("careercompass.db")

cursor = conn.cursor()

cursor.execute("SELECT * FROM student_profiles")

records = cursor.fetchall()

for record in records:
    print(record)

conn.close()