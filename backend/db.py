import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

class DB:

    def __init__(self):

        try:

            self.conn = mysql.connector.connect(

                host=os.getenv('DB_HOST'),

                user=os.getenv('DB_USER'),

                password=os.getenv('DB_PASSWORD'),

                database=os.getenv('DB_NAME')

            )

            self.mycursor = self.conn.cursor()

            print('Connection established')

        except mysql.connector.Error as e:

            print('Connection error:', e)


db = DB()
