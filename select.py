import sqlite3
from pathlib import Path

conn = sqlite3.connect(Path(__file__).resolve().parent / "sqlite.db")
print("STUDENT ID", "STUDENT NAME", "STUDENT CLASS", "STUDENT EMAIL", sep="  ")
for n in conn.execute("SELECT * FROM student ORDER BY st_id"):
    print(n[0], n[1], n[2], n[3], sep="    ")
conn.close()