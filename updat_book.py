import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="kapil",
    database="library"
)

cursor = conn.cursor()
id = input("enter your book id : ")
name = input("enter your book name :")
title = input ("enter your book title:")
quantity = int( input("how many book in integer :"))

quary = ("UPDATE books SET book_name = %s, title = %s, quantity  = %s WHERE book_id = %s;")
value =(name , title , quantity , id)
cursor.execute(quary , value)
conn.commit()
print("book update successfuly")
conn.close()