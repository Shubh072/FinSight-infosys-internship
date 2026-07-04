import mysql.connector
from mysql.connector import Error
from config import *

class Database:

    @staticmethod
    def get_connection():

        try:
            connection = mysql.connector.connect(
                host="localhost",
                port=3306,
                user="root",
                password="2005",
                database="finance_management"
            )

            return connection

        except Error as e:
            print(e)
            return None