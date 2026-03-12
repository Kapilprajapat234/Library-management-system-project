import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="kapil",
    database="library"
)

cursor = conn.cursor()

id = input("Enter book id : ")
name  = input("Enter book name: ")
qty = int(input("Enter quantity: "))
title = input("enter author name :")

query = "INSERT INTO books (book_id, book_name, quantity , title) VALUES (%s,%s,%s,%s)"
values = (id , name, qty , title)

cursor.execute(query, values)
conn.commit()

print("Book added successfully")

conn.close()