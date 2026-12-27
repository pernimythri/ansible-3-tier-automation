# Testing frontend connecting to backend
# from flask import Flask

# app = Flask(__name__)

# @app.route("/")
# def home():
#     return "Backend application is running!"

# if __name__ == "__main__":
#     app.run(host="0.0.0.0", port=8080)

# Connecting flask backend application to mariadb through PyMySQL
import os # to read environment variables
import pymysql # It allows Python to communicate with MariaDB.
from flask import Flask

app = Flask(__name__)

def get_db_connection():  
    connection = pymysql.connect(
        host=os.environ.get("DB_HOST"),
        user=os.environ.get("DB_USER"), 
        password=os.environ.get("DB_PASSWORD"),
        database=os.environ.get("DB_NAME"),
        port=3306
    )
    return connection

@app.route("/")
def home():
    return "Backend application is running!"

@app.route("/db-test")
def db_test():
    try:
        connection = get_db_connection()  # connect to database
        cursor = connection.cursor()
        cursor.execute("SELECT 1")      # after connecting performing sql query in database from backend
        result = cursor.fetchone()
        cursor.close()
        connection.close()
        return f"Database connection successful! Result: {result[0]}"
    except Exception as e:
        app.logger.exception("Database connection failed")
        return "Database connection failed", 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)






