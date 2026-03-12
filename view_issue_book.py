import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="kapil",
    database="library"
)

cursor = conn.cursor()

query = "SELECT * FROM issues"
cursor.execute(query)

data = cursor.fetchall()

for i in data:
    print(i)

conn.close()