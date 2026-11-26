
import streamlit as st
import polars as pl
from datetime import date

from database import (
    create_table,
    add_employee,
    get_all_employees,
    update_employee,
    delete_employee
)

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Employee Management System",
    page_icon="👨‍💼",
    layout="wide"
)

# Create database table
create_table()

# --------------------------------
# LOAD EMPLOYEE DATA
# --------------------------------

columns = [
    "employee_id",
    "name",
    "email",
    "department",
    "job_title",
    "salary",
    "joining_date"
]

employees = get_all_employees()

if employees:
    df = pl.DataFrame(
        employees,
        schema=columns,
        orient="row"
    )
else:
    df = pl.DataFrame(
        schema={
            "employee_id": pl.Int64,
            "name": pl.String,
            "email": pl.String,
            "department": pl.String,
            "job_title": pl.String,
            "salary": pl.Float64,
            "joining_date": pl.String
        }
    )

# --------------------------------
# APPLICATION TITLE
# --------------------------------

st.title("👨‍💼 Employee Management System")

st.write(
    "Manage employee information, salaries, "
    "departments, and records."
)

st.divider()

# --------------------------------
# DASHBOARD STATISTICS
# --------------------------------

total_employees = df.height

total_departments = (
    df["department"].n_unique()
    if not df.is_empty()
    else 0
)

average_salary = (
    df["salary"].mean()
    if not df.is_empty()
    else 0
)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Employees",
    total_employees
)

col2.metric(
    "Total Departments",
    total_departments
)

col3.metric(
    "Average Salary",
    f"₹{average_salary:,.2f}"
)

st.divider()

# --------------------------------
# SIDEBAR NAVIGATION
# --------------------------------

st.sidebar.title("Employee Management")

menu = st.sidebar.radio(
    "Select an option",
    [
        "Dashboard",
        "Add Employee",
        "View Employees",
        "Search Employee",
        "Update Employee",
        "Delete Employee"
    ]
)

# --------------------------------
# DASHBOARD
# --------------------------------

if menu == "Dashboard":

    st.subheader("📊 Dashboard")

    if df.is_empty():

        st.info(
            "No employee records found. "
            "Please add your first employee."
        )

    else:

        st.subheader("Employee Records")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Employees by Department")

        department_data = (
            df.group_by("department")
            .agg(
                pl.len().alias("Employee Count")
            )
            .sort("Employee Count", descending=True)
        )

        st.bar_chart(
            department_data,
            x="department",
            y="Employee Count"
        )

# --------------------------------
# ADD EMPLOYEE
# --------------------------------

elif menu == "Add Employee":

    st.subheader("➕ Add New Employee")

    with st.form("add_employee_form"):

        name = st.text_input("Employee Name")

        email = st.text_input("Email Address")

        department = st.selectbox(
            "Department",
            [
                "IT",
                "HR",
                "Finance",
                "Marketing",
                "Sales",
                "Operations",
                "Other"
            ]
        )

        job_title = st.text_input("Job Title")

        salary = st.number_input(
            "Salary (₹)",
            min_value=0.0,
            step=1000.0
        )

        joining_date = st.date_input(
            "Joining Date",
            value=date.today()
        )

        submit = st.form_submit_button(
            "Add Employee"
        )

        if submit:

            if not name.strip():

                st.error("Please enter employee name.")

            elif not email.strip() or "@" not in email:

                st.error("Please enter a valid email address.")

            elif not job_title.strip():

                st.error("Please enter job title.")

            else:

                try:

                    add_employee(
                        name.strip(),
                        email.strip(),
                        department,
                        job_title.strip(),
                        salary,
                        str(joining_date)
                    )

                    st.success(
                        "Employee added successfully!"
                    )

                    st.rerun()

                except Exception as error:

                    st.error(
                        f"Unable to add employee: {error}"
                    )

# --------------------------------
# VIEW EMPLOYEES
# --------------------------------

elif menu == "View Employees":

    st.subheader("📋 All Employee Records")

    if df.is_empty():

        st.warning("No employee records available.")

    else:

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        csv_data = df.write_csv()

        st.download_button(
            label="Download Employee Records",
            data=csv_data,
            file_name="employee_records.csv",
            mime="text/csv"
        )

# --------------------------------
# SEARCH EMPLOYEE
# --------------------------------

elif menu == "Search Employee":

    st.subheader("🔍 Search Employee")

    search = st.text_input(
        "Enter employee name or ID"
    )

    if search:

        if df.is_empty():

            st.warning("No employee records available.")

        else:

            search_lower = search.lower()

            result = df.filter(
                pl.col("name")
                .str.to_lowercase()
                .str.contains(search_lower, literal=True)
                |
                pl.col("employee_id")
                .cast(pl.String)
                .str.contains(search, literal=True)
            )

            if result.is_empty():

                st.warning("Employee not found.")

            else:

                st.success(
                    f"{result.height} employee(s) found."
                )

                st.dataframe(
                    result,
                    use_container_width=True,
                    hide_index=True
                )

# --------------------------------
# UPDATE EMPLOYEE
# --------------------------------

elif menu == "Update Employee":

    st.subheader("✏️ Update Employee Details")

    if df.is_empty():

        st.warning("No employees available to update.")

    else:

        employee_ids = (
            df["employee_id"].to_list()
        )

        selected_id = st.selectbox(
            "Select Employee ID",
            employee_ids
        )

        employee = df.filter(
            pl.col("employee_id") == selected_id
        ).row(0, named=True)

        with st.form("update_employee_form"):

            new_name = st.text_input(
                "Employee Name",
                value=employee["name"]
            )

            new_email = st.text_input(
                "Email Address",
                value=employee["email"]
            )

            new_department = st.text_input(
                "Department",
                value=employee["department"]
            )

            new_job_title = st.text_input(
                "Job Title",
                value=employee["job_title"]
            )

            new_salary = st.number_input(
                "Salary (₹)",
                min_value=0.0,
                value=float(employee["salary"])
            )

            new_joining_date = st.date_input(
                "Joining Date",
                value=date.fromisoformat(
                    employee["joining_date"]
                )
            )

            update_button = st.form_submit_button(
                "Update Employee"
            )

            if update_button:

                if not new_name.strip():

                    st.error("Employee name is required.")

                elif not new_email.strip() or "@" not in new_email:

                    st.error("Enter a valid email address.")

                elif not new_job_title.strip():

                    st.error("Job title is required.")

                else:

                    try:

                        update_employee(
                            selected_id,
                            new_name.strip(),
                            new_email.strip(),
                            new_department.strip(),
                            new_job_title.strip(),
                            new_salary,
                            str(new_joining_date)
                        )

                        st.success(
                            "Employee updated successfully!"
                        )

                        st.rerun()

                    except Exception as error:

                        st.error(
                            f"Unable to update employee: {error}"
                        )

# --------------------------------
# DELETE EMPLOYEE
# --------------------------------

elif menu == "Delete Employee":

    st.subheader("🗑️ Delete Employee")

    if df.is_empty():

        st.warning("No employees available to delete.")

    else:

        employee_ids = (
            df["employee_id"].to_list()
        )

        selected_id = st.selectbox(
            "Select Employee ID",
            employee_ids
        )

        employee = df.filter(
            pl.col("employee_id") == selected_id
        ).row(0, named=True)

        st.write(
            "Employee Name:",
            employee["name"]
        )

        confirm = st.checkbox(
            "I confirm that I want to delete this employee."
        )

        if st.button("Delete Employee"):

            if confirm:

                try:

                    delete_employee(selected_id)

                    st.success(
                        "Employee deleted successfully!"
                    )

                    st.rerun()

                except Exception as error:

                    st.error(
                        f"Unable to delete employee: {error}"
                    )

            else:

                st.warning(
                    "Please confirm before deleting."
                )

# --------------------------------
# FOOTER
# --------------------------------

st.sidebar.divider()

st.sidebar.caption(
    "Employee Management System"
)

st.sidebar.caption(
    "Level 2 | Intermediate Task 2.1"
)
