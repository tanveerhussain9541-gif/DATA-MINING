"""Week 2 experiment: simple sales data warehouse setup with mysql.connector."""

from pathlib import Path

import mysql.connector


# (a) Business process and dimensions from sample sales dataset
BUSINESS_PROCESS = "Examination"
DIMENSIONS = ["Date", "Student", "Examination center", "Subject"]


# (b) Fact table and dimensions definition (simple version)
FACT_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS fact_examination (
	exam_id INT AUTO_INCREMENT PRIMARY KEY,
    date_id INT,
    student_id INT,
    center_id INT,
    subject_id INT,
    marks_obtained DECIMAL(5,2),
    max_marks DECIMAL(5,2)
)
"""

DIM_TABLES_SQL = [
    """
    CREATE TABLE IF NOT EXISTS dim_date (
        date_id INT PRIMARY KEY,
        full_date DATE
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS dim_student (
        student_id INT PRIMARY KEY,
        student_name VARCHAR(100),
        department VARCHAR(100)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS dim_exam_center (
        center_id INT PRIMARY KEY,
        center_name VARCHAR(100),
        location VARCHAR(100)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS dim_subject (
        subject_id INT PRIMARY KEY,
        subject_name VARCHAR(100),
        course_code VARCHAR(20)
    )
    """
]


def create_schema():
    """Connect to MySQL and create basic data warehouse tables."""
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="TANVEER",
    )
    cursor = connection.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS dw_university")
    cursor.execute("USE dw_university")

    for sql in DIM_TABLES_SQL:
        cursor.execute(sql)
    cursor.execute(FACT_TABLE_SQL)

    connection.commit()
    cursor.close()
    connection.close()


def create_requirement_doc():
    """(c) Create requirement document with scope and content."""
    content = f"""# Week 2 Requirement Document

## Scope
- Build a simple University data warehouse in MySQL.
- Use mysql.connector from Python.
- Create one fact table and four dimension tables.

## Business Process
- {BUSINESS_PROCESS}

## Dimensions
{chr(10).join(f"- {d}" for d in DIMENSIONS)}

## Fact Table
- fact_university(
	exam_id,
    date_id,
    student_id,
    center_id,
    subject_id,
    marks_obtained,
    max_marks
)

## Content Summary
- Sample dataset type: University Examination.
- Star schema structure: 1 fact + 4 dimensions.
- Technology: Python + mysql.connector + MySQL.
"""
    Path("requirements_document.md").write_text(content, encoding="utf-8")


if __name__ == "__main__":
    create_schema()
    create_requirement_doc()
    print("Week 2 experiment completed.")