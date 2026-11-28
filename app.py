import os
import psycopg
from psycopg.rows import dict_row
from flask import Flask, jsonify

app = Flask(__name__)

DB_HOST = os.getenv("DB_HOST", "db")
DB_PORT = int(os.getenv("DB_PORT", "5432"))
DB_NAME = os.getenv("DB_NAME", "university")
DB_USER = os.getenv("DB_USER", "student")
DB_PASSWORD = os.getenv("DB_PASSWORD", "studentpass")
APP_TITLE = os.getenv("APP_TITLE", "Student Service - Lab 7")


def open_connection():
    return psycopg.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        row_factory=dict_row,
    )


@app.get("/")
def index():
    return jsonify(
        {
            "application": APP_TITLE,
            "database_host": DB_HOST,
            "message": "Docker Compose application is running",
        }
    )


@app.get("/students")
def get_students():
    try:
        with open_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, name, group_name, email "
                    "FROM students ORDER BY id"
                )
                students = cursor.fetchall()
        return jsonify(students)
    except Exception as error:
        return (
            jsonify(
                {
                    "error": "Database is unavailable",
                    "details": str(error),
                }
            ),
            503,
        )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=False)
