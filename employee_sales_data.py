# Python & Pandas Code – Data Cleaning & Reporting Automation

```python
# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load Excel File
df = pd.read_excel("employee_sales_data.xlsx")

# Display Original Data
print("Original Dataset")
print(df)

# -----------------------------
# DATA CLEANING
# -----------------------------

# Remove Duplicate Rows
df = df.drop_duplicates()

# Fill Missing Sales Values with Average
df["Monthly_Sales"] = df["Monthly_Sales"].fillna(df["Monthly_Sales"].mean())

# Fill Missing Attendance with Average
df["Attendance_%"] = df["Attendance_%"].fillna(df["Attendance_%"].mean())

# Standardize Text Columns
df["Department"] = df["Department"].str.title()
df["City"] = df["City"].str.title()

# Check Null Values
print("\nMissing Values")
print(df.isnull().sum())

# Save Cleaned Data
df.to_excel("cleaned_employee_sales_data.xlsx", index=False)

print("\nCleaned Dataset")
print(df)

# -----------------------------
# REPORTING & ANALYSIS
# -----------------------------

# Department-wise Total Sales
dept_sales = df.groupby("Department")["Monthly_Sales"].sum()

print("\nDepartment-wise Sales")
print(dept_sales)

# Average Attendance
avg_attendance = df["Attendance_%"].mean()

print("\nAverage Attendance")
print(avg_attendance)

# Top Performing Employee
top_employee = df.loc[df["Monthly_Sales"].idxmax()]

print("\nTop Performing Employee")
print(top_employee)

# -----------------------------
# VISUALIZATION
# -----------------------------

# Bar Chart for Department Sales
dept_sales.plot(kind="bar")

plt.title("Department-wise Monthly Sales")
plt.xlabel("Department")
plt.ylabel("Sales")
plt.show()
```
