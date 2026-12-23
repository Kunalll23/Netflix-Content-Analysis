
# =====================================================
# PROJECT: NETFLIX CONTENT & TREND ANALYSIS
# FILE: data_inspection.py
# PURPOSE: Inspect Dataset
# =====================================================


# 1. Import libraries

import pandas as pd
import sqlite3
from pathlib import Path


# 2. Define project paths

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "Database" / "netflix.db"


# 3. Connect to SQLite database

conn = sqlite3.connect(DB_PATH)

cursor = conn.cursor()

cursor.execute("""
SELECT *
FROM netflix_titles;
""")

data = cursor.fetchall()

columns = [description[0] for description in cursor.description]

conn.close()

netflix_df = pd.DataFrame(data, columns=columns)


print("=" * 60)
print("DATA INSPECTION STARTED")
print("=" * 60)


# 4. Display first 5 records

print("\n1. FIRST 5 RECORDS")

print(netflix_df.head())


# 5. Check dataset shape

print("\n2. DATASET SHAPE")

print("Rows:", netflix_df.shape[0])

print("Columns:", netflix_df.shape[1])


# 6. Check column names

print("\n3. COLUMN NAMES")

print(netflix_df.columns.tolist())


# 7. Check data types

print("\n4. DATA TYPES")

print(netflix_df.dtypes)


# 8. Check missing values

print("\n5. MISSING VALUES")

print(netflix_df.isnull().sum())

print(
    "\nTotal Missing Values:",
    netflix_df.isnull().sum().sum()
)


# 9. Check duplicate records

print("\n6. DUPLICATE RECORDS")

print(
    "Duplicate Records:",
    netflix_df.duplicated().sum()
)


# 10. Check unique content types

print("\n7. CONTENT TYPES")

print(netflix_df["type"].value_counts(dropna=False))


# 11. Check numerical information

print("\n8. NUMERICAL INFORMATION")

print(netflix_df.describe())


print("\n" + "=" * 60)
print("DATA INSPECTION COMPLETED SUCCESSFULLY!")
print("=" * 60)
