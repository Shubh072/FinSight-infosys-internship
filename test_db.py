from database.db import Database

connection = Database.get_connection()

if connection:
    print("Connection Successful")
    connection.close()
else:
    print("Connection Failed")