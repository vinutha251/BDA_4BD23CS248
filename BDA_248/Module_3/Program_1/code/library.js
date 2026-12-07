use college_library
db.Books.drop()
db.Books.insertMany([
 {book_id:1,title:"Wings of Fire",author:"A. P. J. Abdul Kalam",year:1999,category:"Biography"},
 {book_id:2,title:"The Alchemist",author:"Paulo Coelho",year:1988,category:"Fiction"},
 {book_id:3,title:"Clean Code",author:"Robert C. Martin",year:2008,category:"Technology"}
])
print("ALL BOOKS"); printjson(db.Books.find().toArray())
db.Books.updateOne({book_id:2},{$set:{author:"Paulo Coelho (updated)"}})
print("UPDATED AUTHOR"); printjson(db.Books.find({book_id:2}).toArray())
db.Books.deleteOne({book_id:3})
print("AFTER DELETION"); printjson(db.Books.find().toArray())
