import MySQLdb

try:
    db = MySQLdb.connect(host="localhost", user="root", passwd="root")
    cursor = db.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS library_db")
    print("Database 'library_db' created successfully")
except Exception as e:
    print(f"Error creating database: {e}")
finally:
    if 'db' in locals():
        db.close()
