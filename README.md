
# Employee Management System

## Project Overview

The Employee Management System is an intermediate-level Python project developed to manage employee information efficiently.

This application allows users to add, view, search, update, and delete employee records using a simple and interactive web dashboard.

## Features

- Employee Dashboard
- Add New Employee
- View All Employees
- Search Employee by Name or ID
- Update Employee Details
- Delete Employee Records
- Department-wise Employee Statistics
- Average Salary Calculation
- Download Employee Records as CSV

## Technologies Used

- Python
- Streamlit
- SQLite
- Polars

## Project Folder Structure

```text
Employee_Management_System/
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── employees.db
│
└── .venv/
```

## Installation

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

```bash
cd Employee_Management_System
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows:

```bash
.venv\Scripts\activate
```

### Step 5: Install Required Libraries

```bash
pip install -r requirements.txt
```

## How to Run the Project

Run the following command in the terminal:

```bash
streamlit run app.py
```

The Employee Management System will open in your web browser.

## Database

The project uses SQLite to store employee information.

The database file is:

```text
data/employees.db
```

The database is automatically created when the application runs.

## CRUD Operations

- Create: Add new employee records.
- Read: View and search employee information.
- Update: Modify employee details.
- Delete: Remove employee records.

## Project Objective

The main objective of this project is to develop an employee management application that simplifies employee record maintenance and demonstrates Python programming, database connectivity, and data processing skills.

## Author

Nandini Asadhi

## Project Level

Level 2 - Intermediate

## Task

Task 2.1 - Employee Management System
