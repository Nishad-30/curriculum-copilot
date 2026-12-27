import csv, sqlite3

TOTALS = {1: 18.5, 2: 23.5, 3: 27.5, 4: 20.5, 5: 22, 6: 17, 7: 18, 8: 16}

db = sqlite3.connect("courses.db")
db.execute("DROP TABLE IF EXISTS courses")
db.execute("CREATE TABLE courses (semester INT, code TEXT, title TEXT, credits REAL, pdf_page INT)")
with open("courses.csv", newline="") as f:
    db.executemany("INSERT INTO courses VALUES (:semester, :code, :title, :credits, :pdf_page)", csv.DictReader(f))

for sem, expected in TOTALS.items():
    got = db.execute("SELECT SUM(credits) FROM courses WHERE semester = ?", (sem,)).fetchone()[0]
    assert got == expected, f"Semester {sem}: got {got}, PDF says {expected}"

db.commit()
print("All semester totals match. Overall:", sum(TOTALS.values()))
