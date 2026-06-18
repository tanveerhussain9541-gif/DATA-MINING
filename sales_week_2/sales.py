"""Week 2 experiment: simple sales data warehouse setup with mysql.connector."""

from pathlib import Path

import mysql.connector


# (a) Business process and dimensions from sample sales dataset
BUSINESS_PROCESS = "Sales"
DIMENSIONS = ["Date", "Customer", "Product", "Store"]


# (b) Fact table and dimensions definition (simple version)
FACT_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS fact_sales (
	sales_id INT AUTO_INCREMENT PRIMARY KEY,
	date_id INT,
	customer_id INT,
	product_id INT,
	store_id INT,
	quantity INT,
	amount DECIMAL(10,2)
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
	CREATE TABLE IF NOT EXISTS dim_customer (
		customer_id INT PRIMARY KEY,
		customer_name VARCHAR(100)
	)
	""",
    """
	CREATE TABLE IF NOT EXISTS dim_product (
		product_id INT PRIMARY KEY,
		product_name VARCHAR(100),
		category VARCHAR(50)
	)
	""",
    """
	CREATE TABLE IF NOT EXISTS dim_store (
		store_id INT PRIMARY KEY,
		store_name VARCHAR(100),
		region VARCHAR(50)
	)
	""",
]


def create_schema():
    """Connect to MySQL and create basic data warehouse tables."""
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="TANVEER",
    )
    cursor = connection.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS dw_sales")
    cursor.execute("USE dw_sales")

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
- Build a simple Sales data warehouse in MySQL.
- Use mysql.connector from Python.
- Create one fact table and four dimension tables.

## Business Process
- {BUSINESS_PROCESS}

## Dimensions
{chr(10).join(f"- {d}" for d in DIMENSIONS)}

## Fact Table
- fact_sales(sales_id, date_id, customer_id, product_id, store_id, quantity, amount)

## Content Summary
- Sample dataset type: Sales.
- Star schema structure: 1 fact + 4 dimensions.
- Technology: Python + mysql.connector + MySQL.
"""
    Path("requirements_document.md").write_text(content, encoding="utf-8")


if __name__ == "__main__":
    create_schema()
    create_requirement_doc()
    print("Week 2 experiment completed.")