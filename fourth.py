import sqlite3

print("=" * 70)
print("AGGREGATE FACT TABLES AND SLOWLY CHANGING DIMENSIONS")
print("=" * 70)
# Create in-memory database
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()
# =====================================================
# CREATE CUSTOMER DIMENSION (SCD TYPE-2)
# =====================================================
cursor.execute(""" 
CREATE TABLE DIM_CUSTOMER ( 
CustomerKey INTEGER PRIMARY KEY, 
CustomerID INTEGER, 
CustomerName TEXT, 
City TEXT, 
StartDate TEXT, 
EndDate TEXT, 
IsCurrent TEXT 
) 
""")
# =====================================================
# CREATE SALES FACT TABLE
# =====================================================
cursor.execute(""" 
CREATE TABLE FACT_SALES ( 
SalesID INTEGER PRIMARY KEY, 
CustomerKey INTEGER, 
SaleDate TEXT, 
Amount REAL, 
FOREIGN KEY(CustomerKey) 
REFERENCES DIM_CUSTOMER(CustomerKey) 
) 
""")
# =====================================================
# INSERT INITIAL CUSTOMER RECORDS
# =====================================================
customers = [
    (1, 101, "Ali", "Srinagar", "2025-01-01", None, "Y"),
    (2, 102, "John", "Jammu", "2025-01-01", None, "Y"),
]
cursor.executemany(
    """ 
INSERT INTO DIM_CUSTOMER 
VALUES (?,?,?,?,?,?,?) 
""",
    customers,
)
# =====================================================
# INSERT SALES DATA
# =====================================================
sales = [
    (1, 1, "2025-01-15", 5000),
    (2, 1, "2025-01-20", 3000),
    (3, 2, "2025-01-25", 7000),
    (4, 1, "2025-02-10", 6000),
    (5, 2, "2025-02-18", 8000),
    (6, 1, "2025-03-05", 4000),
]
cursor.executemany(
    """ 
INSERT INTO FACT_SALES 
VALUES (?,?,?,?) 
""",
    sales,
)
conn.commit()
# =====================================================
# PROBLEM (A)
# CREATE AGGREGATE FACT TABLE
# =====================================================
print("\n" + "=" * 70)
print("A. AGGREGATE FACT TABLE - MONTHLY SALES TOTALS")
print("=" * 70)
cursor.execute(""" 
CREATE TABLE AGG_MONTHLY_SALES AS 
SELECT 
substr(SaleDate,1,7) AS Month, 
SUM(Amount) AS MonthlyTotal 
FROM FACT_SALES 
GROUP BY substr(SaleDate,1,7) 
""")
cursor.execute("SELECT * FROM AGG_MONTHLY_SALES")
print("\nMonth\t\tTotal Sales")
for row in cursor.fetchall():
    print(row[0], "\t", row[1])
# =====================================================
# PROBLEM (B)
# SLOWLY CHANGING DIMENSION TYPE-2
# =====================================================
print("\n" + "=" * 70)
print("B. SLOWLY CHANGING DIMENSION UPDATE")
print("=" * 70)
print("\nCustomer Ali moves from Srinagar to Delhi")
# Expire old record
cursor.execute(""" 
UPDATE DIM_CUSTOMER 
SET EndDate='2025-04-01', 
    IsCurrent='N' 
WHERE CustomerID=101 
AND IsCurrent='Y' 
""")

# Insert new version
cursor.execute(""" 
INSERT INTO DIM_CUSTOMER 
VALUES ( 
    3, 
    101, 
    'Ali', 
    'Delhi', 
    '2025-04-01', 
    NULL, 
    'Y' 
) 
""")

conn.commit()

# Display all versions
cursor.execute(""" 
SELECT * 
FROM DIM_CUSTOMER 
ORDER BY CustomerID, CustomerKey 
""")
print("\nDimension Records After Update:\n")
for row in cursor.fetchall():
    print(row)
# =====================================================
# PROBLEM (C)
# HISTORICAL VS CURRENT DATA
# =====================================================
print("\n" + "=" * 70)
print("C. HISTORICAL VS CURRENT DIMENSION DATA")
print("=" * 70)
print("\nCURRENT CUSTOMER RECORDS")
cursor.execute(""" 
SELECT CustomerID, 
CustomerName, 
City 
FROM DIM_CUSTOMER 
WHERE IsCurrent='Y' 
""")
for row in cursor.fetchall():
    print(row)

print("\nHISTORICAL CUSTOMER RECORDS")

cursor.execute(""" 
SELECT CustomerID, 
       CustomerName, 
       City, 
       StartDate, 
       EndDate 
FROM DIM_CUSTOMER 
WHERE IsCurrent='N' 
""")

for row in cursor.fetchall():
    print(row)

# =====================================================
# SALES ANALYSIS USING CURRENT DIMENSIONS
# =====================================================

print("\n" + "=" * 70)
print("AGGREGATE SALES ANALYSIS")
print("=" * 70)

cursor.execute(""" 
SELECT 
SUM(Amount) 
FROM FACT_SALES 
""")
total = cursor.fetchone()[0]
print("\nOverall Revenue =", total)
# =====================================================
# LEARNING OUTCOMES
# =====================================================
print("\n" + "=" * 70)
print("LEARNING OUTCOMES")
print("=" * 70)
print(""" 
1. Created Aggregate Fact Table 
2. Computed Monthly Sales Totals 
3. Implemented Slowly Changing Dimension (Type-2) 
4. Maintained Historical Records 
5. Identified Current Records 
6. Queried Historical vs Current Data 
7. Understood Data Warehouse Maintenance Concepts 
""")
conn.close()
