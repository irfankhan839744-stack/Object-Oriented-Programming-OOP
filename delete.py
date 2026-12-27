import sqlite3
from pathlib import Path

conn = sqlite3.connect(Path(__file__).resolve().parent / "sqlite.db")
st_id = input("Enter the student Id:- ").strip()
cursor = conn.execute("DELETE FROM student WHERE st_id = ?", (st_id,))
conn.commit()
if cursor.rowcount:
    print(f"Student ID {st_id} deleted.")
else:
    print(f"Student ID {st_id} was not found.")
conn.close()