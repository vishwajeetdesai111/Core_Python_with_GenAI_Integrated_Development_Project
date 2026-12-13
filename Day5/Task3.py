
import sqlite3

# Connect to database
con = sqlite3.connect("employee.db")
cur = con.cursor()

# Create employee table
cur.execute("""
CREATE TABLE IF NOT EXISTS emp (
    empID INTEGER,
    empName TEXT,
    empDept TEXT,
    empPlace TEXT,
    empCost REAL
)
""")

# Open CSV file and read line by line
with open("Emp.csv", "r") as fp:
    for line in fp:
        data = line.strip().split(",")

        if len(data) == 5:
            cur.execute("""
            INSERT INTO emp
            (empID, empName, empDept, empPlace, empCost)
            VALUES (?, ?, ?, ?, ?)
            """, (data[0], data[1], data[2], data[3], data[4]))

# Commit database
con.commit()

# Read department from STDIN
dept = input("Enter employee department: ")

# Search matching department records
cur.execute("SELECT * FROM emp WHERE empDept = ?", (dept,))
records = cur.fetchall()

# Open log file in append mode
fp = open("r1.log", "a")

# Write matching employee details
for row in records:
    empName = row[1]
    empDept = row[2]
    empCost = row[4]
    print(f"{empName}:{empDept}:{empCost}")
    fp.write(f"{empName}:{empDept}:{empCost}\n")

# Close file
fp.close()

# Close database
con.close()

print("Employee records processed successfully.")
print("Matching records written to r1.log")

