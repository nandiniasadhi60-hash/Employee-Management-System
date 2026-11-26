
import sqlite3
from pathlib import Path

# -----------------------------
# DATABASE FILE LOCATION
# -----------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATABASE_PATH = DATA_DIR / "employees.db"


# -----------------------------
# DATABASE CONNECTION
# -----------------------------

def get_connection():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)

    return connection


# -----------------------------
# CREATE EMPLOYEE TABLE
# -----------------------------

def create_table():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            employee_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            department TEXT NOT NULL,
            job_title TEXT NOT NULL,
            salary REAL NOT NULL CHECK (salary >= 0),
            joining_date TEXT NOT NULL
        )
    """)

    connection.commit()

    connection.close()


# -----------------------------
# ADD EMPLOYEE
# -----------------------------

def add_employee(
    name,
    email,
    department,
    job_title,
    salary,
    joining_date
):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO employees (
            name,
            email,
            department,
            job_title,
            salary,
            joining_date
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        name,
        email,
        department,
        job_title,
        salary,
        joining_date
    ))

    connection.commit()

    connection.close()


# -----------------------------
# GET ALL EMPLOYEES
# -----------------------------

def get_all_employees():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            employee_id,
            name,
            email,
            department,
            job_title,
            salary,
            joining_date
        FROM employees
        ORDER BY employee_id
    """)

    employees = cursor.fetchall()

    connection.close()

    return employees


# -----------------------------
# UPDATE EMPLOYEE
# -----------------------------

def update_employee(
    employee_id,
    name,
    email,
    department,
    job_title,
    salary,
    joining_date
):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        UPDATE employees
        SET
            name = ?,
            email = ?,
            department = ?,
            job_title = ?,
            salary = ?,
            joining_date = ?
        WHERE employee_id = ?
    """, (
        name,
        email,
        department,
        job_title,
        salary,
        joining_date,
        employee_id
    ))

    connection.commit()

    connection.close()


# -----------------------------
# DELETE EMPLOYEE
# -----------------------------

def delete_employee(employee_id):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM employees
        WHERE employee_id = ?
    """, (employee_id,))

    connection.commit()

    connection.close()


# -----------------------------
# GET EMPLOYEE BY ID
# -----------------------------

def get_employee_by_id(employee_id):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM employees
        WHERE employee_id = ?
    """, (employee_id,))

    employee = cursor.fetchone()

    connection.close()

    return employee
