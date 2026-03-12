import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="kapil",
    database="library"
)

cursor = conn.cursor()

id = input("enter book id: ")
name = input("enter book name: ")

query = "SELECT * FROM books WHERE id=%s AND name=%s"
values = (id, name)

cursor.execute(query, values)

for i in cursor:
    print(i)

input("Press Enter to go back to menu...")
conn.close()