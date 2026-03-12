import mysql.connector

conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "kapil",
    database = "library"
)
cursor = conn.cursor()
id = input("enter your book  issue id : ")
student_id = input("enter your student id :")
date = input("enter your issue data :")
book_id = input("enter your book id :")

query = "INSERT INTO issues (issue_id, student_id, issue_date, book_id) VALUES (%s,%s,%s,%s)"
value = (id , student_id , date , book_id)

cursor.execute(query , value)
conn.commit()

print ("your book issue date added sucessfully ")
print("thankyou")
conn.close()