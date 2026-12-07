import csv, os
from pathlib import Path
import mysql.connector
csvfile=Path(__file__).resolve().parents[1]/"data"/"students.csv"
conn=mysql.connector.connect(host="localhost",user=os.getenv("MYSQL_USER","root"),password=os.getenv("MYSQL_PASSWORD",""))
cur=conn.cursor()
cur.execute("CREATE DATABASE IF NOT EXISTS college_db"); cur.execute("USE college_db")
cur.execute("CREATE TABLE IF NOT EXISTS students (student_id INT PRIMARY KEY,name VARCHAR(60),department VARCHAR(20),year INT,marks DECIMAL(5,2))")
with open(csvfile,newline="",encoding="utf-8") as f: rows=list(csv.DictReader(f))
sql="INSERT INTO students VALUES (%(student_id)s,%(name)s,%(department)s,%(year)s,%(marks)s) ON DUPLICATE KEY UPDATE name=VALUES(name),department=VALUES(department),year=VALUES(year),marks=VALUES(marks)"
cur.executemany(sql,rows); conn.commit()
print("MySQL records inserted/updated:",cur.rowcount)
cur.execute("SELECT * FROM students ORDER BY student_id")
for row in cur.fetchall(): print(row)
cur.close(); conn.close()
