import mysql.connector
from getpass import getpass

try:
    connection = mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password=getpass("Enter MySQL password: "),
        database="little_lemon_booking"
    )

    print("Connected to Little Lemon database!")

    cursor = connection.cursor()
    cursor.execute("SHOW TABLES")

    print("\nDatabase tables:")
    for table in cursor.fetchall():
        print(table[0])

    cursor.close()
    connection.close()

except mysql.connector.Error as error:
    print("Database connection error:", error)
