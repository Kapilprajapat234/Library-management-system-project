import mysql.connector

conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "kapil",
    database="library",
)

cursor = conn.cursor()
id = input("enter book id : ")
name = input("enter book name : ")

query = "DELETE FROM books where book_id = %s and book_name =%s " 
value = (id , name)

cursor.execute(query , value)
conn.commit()
conn.close()
