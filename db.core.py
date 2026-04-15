##DataBase
import sqlite3 as sql

with sql.connect("baza.db") as con:
    cur = con.cursor()

    cur.execute("""CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY,
    first_name TEXT,
    last_name TEXT,
    age INTEGER
)""")

cur.execute("""CREATE TABLE IF NOT EXISTS xaridlar(
    id INTEGER PRIMARY KEY,
    student_id INTEGER,
    product_name TEXT,
    price INTEGER
)""")

cur.execute("""INSERT OR IGNORE INTO students(id, first_name, last_name, age)
            VALUES (1, 'Abdulaziz', 'Palvanboyev', 15)""")

cur.execute("""INSERT OR IGNORE INTO students(id, student_id, product_name, price)
            VALUES (2, 'SHokirjon', 'Salayev', 17)""")

cur.execute("""INSERT OR IGNORE INTO students(id, student_id, product_name, price)
            VALUES (1, 1, 'Uzum', 17000)""")

cur.execute("""INSERT OR IGNORE INTO students(id, student_id, product_name, price)
            VALUES (2, 1, 'Anor', 25000)""")

cur.execute("""INSERT OR IGNORE INTO students(id, student_id, product_name, price)
            VALUES (3, 1, 'Qazi', 150000)""")

cur.execute("""INSERT OR IGNORE INTO students(id, student_id, product_name, price)
            VALUES (4, 2, 'Noutbook', 6500000)""")

print("=" * 50)
print("students jadvalidagi foydalanuvchilar ro'yxati: ")
cur.execute("SELECT * FROM students")
for row in cur.fetchall():
    print(row)
print("=" * 50)
print("Xaridlar jadvalidagi xaridlar ro'yxati: ")
cur.execute("SELECT * FROM xaridlar")
for row in cur.fetchall():
    print(row)
print("=" * 50)

con.commit()