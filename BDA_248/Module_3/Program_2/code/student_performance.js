use college_performance
db.Student.drop()
db.Student.insertMany([
 {roll_no:1,name:"Ananya",marks:89},{roll_no:2,name:"Arjun",marks:76},
 {roll_no:3,name:"Diya",marks:94},{roll_no:4,name:"Rohan",marks:68},
 {roll_no:5,name:"Kavya",marks:85}
])
print("STUDENTS WITH MARKS ABOVE 80, DESCENDING:")
printjson(db.Student.find({marks:{$gt:80}}).sort({marks:-1}).toArray())
