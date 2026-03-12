import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="kapil",
    database="library"
)

cursor = conn.cursor()

id = input("enter issue id to return book: ")
return_date = input("enter return date (YYYY-MM-DD): ")

query = "UPDATE issues SET return_date=%s WHERE issue_id=%s"
value = (return_date, id)

cursor.execute(query, value)
conn.commit()

print("book returned successfully")
conn.close()