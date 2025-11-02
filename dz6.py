import sqlite3

conn = sqlite3.connect('school.db')
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        grade TEXT
    )
""")
conn.commit()
conn.close()


class Database:
    def __init__(self, db_name="school.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                age INTEGER,
                grade TEXT
            )
        """)
        self.conn.commit()

    def close(self):
        self.conn.close()


class Student(Database):
    def __init__(self, name, age, grade):
        super().__init__()
        self.name = name
        self.age = age
        self.grade = grade

    def save(self):
        self.cursor.execute("""
            INSERT INTO students (name, age, grade)
            VALUES (?, ?, ?)
        """, (self.name, self.age, self.grade))
        self.conn.commit()
        self.close()

    @classmethod
    def all(cls):
        conn = sqlite3.connect("school.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM students")
        data = cursor.fetchall()
        conn.close()
        return data

    @classmethod
    def find_by_name(cls, name):
        conn = sqlite3.connect("school.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM students WHERE name = ?", (name,))
        data = cursor.fetchall()
        conn.close()
        return data

    @classmethod
    def update_grade(cls, student_id, new_grade):
        conn = sqlite3.connect("school.db")
        cursor = conn.cursor()
        cursor.execute("UPDATE students SET grade = ? WHERE id = ?", (new_grade, student_id))
        conn.commit()
        conn.close()

    @classmethod
    def delete(cls, student_id):
        conn = sqlite3.connect("school.db")
        cursor = conn.cursor()
        cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
        conn.commit()
        conn.close()


student1 = Student("Islam", 17, "10")
student1.save()

student2 = Student("Madina", 16, "10")
student2.save()

student3 = Student("Aman", 18, "11")
student3.save()

print(Student.all())

print(Student.find_by_name("Islam"))

Student.update_grade(1, "11")
print(Student.all())

Student.delete(1)
print(Student.all())
