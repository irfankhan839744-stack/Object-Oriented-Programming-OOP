import sqlite3
from pathlib import Path

conn = sqlite3.connect(Path(__file__).resolve().parent / "sqlite.db")
print("STUDENT ID", "STUDENT NAME", "STUDENT CLASS", "STUDENT EMAIL", sep="  ")
for n in conn.execute("SELECT * FROM student ORDER BY st_id"):
    print(n[0], n[1], n[2], n[3], sep="    ")

print("")
print("")
st_name=input("Enter the student Name:- ")
st_class=input("Enter the student Name:- ")
#"SELECT * FROM student where st_name  like '%"+st_name+
# and
#or


data=conn.execute("SELECT * FROM student where st_name like  '%"+st_name+"%'      or  st_class='"+st_class +"'   ")                  
for n in data:
    print(n[0], n[1], n[2], n[3], sep="    ")
