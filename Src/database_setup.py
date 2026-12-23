
# =====================================================
# PROJECT: NETFLIX CONTENT & TREND ANALYSIS
# FILE: database_setup.py
# PURPOSE: Create SQLite Database and Import Dataset
# =====================================================


# 1. Import libraries

import pandas as pd
import sqlite3
from pathlib import Path


# 2. Define project paths

BASE_DIR = Path(__file__).resolve().parent.parent

CSV_PATH = BASE_DIR / "Data" / "Raw" / "netflix_titles.csv"

DB_PATH = BASE_DIR / "Database" / "netflix.db"

DB_PATH.parent.mkdir(parents=True, exist_ok=True)


# 3. Load original dataset

netflix_df = pd.read_csv(CSV_PATH)

print("=" * 60)
print("DATABASE SETUP STARTED")
print("=" * 60)

print("\nOriginal Dataset Shape:", netflix_df.shape)


# 4. Connect to SQLite database

conn = sqlite3.connect(DB_PATH)

cursor = conn.cursor()


# 5. Create database table

cursor.execute("""
DROP TABLE IF EXISTS netflix_titles;
""")

cursor.execute("""
CREATE TABLE netflix_titles (
    show_id TEXT,
    type TEXT,
    title TEXT,
    director TEXT,
    cast TEXT,
    country TEXT,
    date_added TEXT,
    release_year INTEGER,
    rating TEXT,
    duration TEXT,
    listed_in TEXT,
    description TEXT
);
""")


# 6. Insert dataset records into database

netflix_df.to_sql(
    "netflix_titles",
    conn,
    if_exists="append",
    index=False
)

conn.commit()

print("\nDataset Imported Successfully!")


# 7. Check database records

print("\n1. CHECKING DATABASE RECORDS")

cursor.execute("""
SELECT COUNT(*)
FROM netflix_titles;
""")

total_records = cursor.fetchone()[0]

print("Total Records:", total_records)


# 8. Display first 5 records

print("\n2. DISPLAYING FIRST 5 RECORDS")

cursor.execute("""
SELECT *
FROM netflix_titles
LIMIT 5;
""")

data = cursor.fetchall()

for row in data:
    print(row)


# 9. Check table structure

print("\n3. CHECKING TABLE STRUCTURE")

cursor.execute("""
PRAGMA table_info(netflix_titles);
""")

columns = cursor.fetchall()

for column in columns:
    print(column[1], "-", column[2])


# 10. Close database connection

conn.close()


print("\nDatabase Location:", DB_PATH)

print("\n" + "=" * 60)
print("DATABASE SETUP COMPLETED SUCCESSFULLY!")
print("=" * 60)
