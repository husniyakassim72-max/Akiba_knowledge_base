
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

connection = None
cursor = None

try:
    connection = psycopg2.connect(
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT")
    )

    cursor = connection.cursor()

    cursor.execute("""
        SELECT username, COUNT(documents.id) AS total_documents
        FROM users
        LEFT JOIN documents
        ON users.id = documents.user_id
        GROUP BY users.username
        ORDER BY total_documents DESC;
    """)

    results = cursor.fetchall()

    print("Database connected successfully!")
    print("Documents per user:")

    for row in results:
        print(row)

except psycopg2.Error as error:
    print("Database connection error:", error)

finally:
    if cursor is not None:
        cursor.close()

    if connection is not None:
        connection.close()
        print("Database connection closed.")
