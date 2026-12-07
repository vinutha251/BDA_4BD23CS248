import csv
from pathlib import Path
from pymongo import MongoClient, UpdateOne
csvfile=Path(__file__).resolve().parents[1]/"data"/"students.csv"
client=MongoClient("mongodb://localhost:27017/",serverSelectionTimeoutMS=5000); client.admin.command("ping")
coll=client["college_db"]["students"]
with open(csvfile,newline="",encoding="utf-8") as f: rows=list(csv.DictReader(f))
docs=[{"student_id":int(r["student_id"]),"name":r["name"],"department":r["department"],"year":int(r["year"]),"marks":float(r["marks"])} for r in rows]
res=coll.bulk_write([UpdateOne({"student_id":d["student_id"]},{"$set":d},upsert=True) for d in docs])
print("MongoDB new records:",res.upserted_count,"updated:",res.modified_count)
for d in coll.find({},{"_id":0}).sort("student_id",1): print(d)
client.close()
