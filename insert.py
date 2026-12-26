import sqlite3
from pathlib import Path

conn = sqlite3.connect(Path(__file__).resolve().parent / "sqlite.db")
ins='''
    insert into student (st_name,st_class,st_email) VALUES 
      ('ravi','12th',"ravi@gmail.com")

'''
conn.execute(ins)
conn.commit()
conn.close()