import psycopg2
from psycopg2.extras import RealDictCursor

DB_NAME = "students_db"
DB_USER = "app_user"
DB_PASSWORD = "hari"   # <-- your app_user password
DB_HOST = "localhost"
DB_PORT = "5432"

def get_conn():
    return psycopg2.connect(
        dbname=DB_NAME, user=DB_USER, password=DB_PASSWORD,
        host=DB_HOST, port=DB_PORT
    )

# 1) READ
def getAllStudents():
    with get_conn() as conn, conn.cursor(cursor_factory=RealDictCursor) as cur:
        cur.execute("""
            SELECT student_id, first_name, last_name, email, enrollment_date
            FROM students
            ORDER BY student_id;
        """)
        rows = cur.fetchall()
        print("== getAllStudents() ==")
        for r in rows:
            print(dict(r))
        return rows

# 2) CREATE
def addStudent(first_name, last_name, email, enrollment_date):
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("""
            INSERT INTO students (first_name, last_name, email, enrollment_date)
            VALUES (%s, %s, %s, %s)
            RETURNING student_id;
        """, (first_name, last_name, email, enrollment_date))
        new_id = cur.fetchone()[0]
        conn.commit()
        print(f"== addStudent() == Inserted student_id={new_id}")
        return new_id

# 3) UPDATE
def updateStudentEmail(student_id, new_email):
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("""
            UPDATE students
               SET email = %s
             WHERE student_id = %s;
        """, (new_email, student_id))
        conn.commit()
        print(f"== updateStudentEmail() == Updated student_id={student_id} to {new_email}")

# 4) DELETE
def deleteStudent(student_id):
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("DELETE FROM students WHERE student_id = %s;", (student_id,))
        conn.commit()
        print(f"== deleteStudent() == Deleted student_id={student_id}")

# Demo run
if __name__ == "__main__":
    print("✅ Connected and starting demo…")

    getAllStudents()
    sid = addStudent("Alice", "Wonder", "alice.wonder@example.com", "2023-09-03")
    getAllStudents()
    updateStudentEmail(sid, "alice.updated@example.com")
    getAllStudents()
    deleteStudent(sid)
    getAllStudents()

    print("✅ Demo complete.")
