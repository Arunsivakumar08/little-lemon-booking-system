import mysql.connector
from getpass import getpass

conn = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password=getpass("MySQL password: "),
    database="little_lemon_booking"
)

cursor = conn.cursor()
cursor.callproc("GetMaxQuantity")

for result in cursor.stored_results():
    print("Maximum order quantity:", result.fetchall())

cursor.close()
conn.close()
