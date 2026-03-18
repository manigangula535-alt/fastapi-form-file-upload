import mysql.connector

try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",  
        database="fastapi_db"
    )

    cursor = db.cursor()
    print("MySQL Connected Successfully")

except Exception as e:
    print("Database Error:", e)