
# =====================================================
# PROJECT: NETFLIX CONTENT & TREND ANALYSIS
# FILE: data_preprocessing.py
# PURPOSE: Data Cleaning and Preprocessing
# =====================================================


# 1. Import libraries

import pandas as pd
import sqlite3
from pathlib import Path


# 2. Define project paths

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "Database" / "netflix.db"

OUTPUT_DIR = BASE_DIR / "Data" / "Processed"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# 3. Read data from SQLite database

conn = sqlite3.connect(DB_PATH)

netflix_df = pd.read_sql_query(
    "SELECT * FROM netflix_titles",
    conn
)

print("=" * 50)
print("DATA PREPROCESSING STARTED")
print("=" * 50)

print("\nOriginal Dataset Shape:", netflix_df.shape)


# 4. Standardize text columns

text_columns = netflix_df.select_dtypes(include="object").columns

netflix_df[text_columns] = netflix_df[text_columns].apply(
    lambda column: column.str.strip().replace("", pd.NA)
)


# 5. Check and remove duplicate records

print("\nDuplicate Records:", netflix_df.duplicated().sum())

netflix_df = netflix_df.drop_duplicates()


# 6. Convert date and release year

netflix_df["date_added"] = pd.to_datetime(
    netflix_df["date_added"],
    errors="coerce"
)

netflix_df["release_year"] = pd.to_numeric(
    netflix_df["release_year"],
    errors="coerce"
).astype("Int64")


# 7. Extract movie duration and TV seasons

netflix_df["movie_duration_min"] = pd.to_numeric(
    netflix_df["duration"].str.extract(r"(\d+)\s*min", expand=False),
    errors="coerce"
).astype("Int64")

netflix_df["tv_seasons"] = pd.to_numeric(
    netflix_df["duration"].str.extract(r"(\d+)\s*Season", expand=False),
    errors="coerce"
).astype("Int64")


# 8. Create date-based columns

netflix_df["date_added_year"] = netflix_df["date_added"].dt.year

netflix_df["date_added_month"] = netflix_df["date_added"].dt.month

netflix_df["date_added_month_name"] = netflix_df["date_added"].dt.month_name()


# 9. Display preprocessing results

print("\nMissing Values:", netflix_df.isnull().sum().sum())

print("\nContent Types:")
print(netflix_df["type"].value_counts(dropna=False))

print("\nMovies with Missing Duration:",
      netflix_df.loc[
          netflix_df["type"] == "Movie",
          "movie_duration_min"
      ].isnull().sum())

print("\nTV Shows with Missing Seasons:",
      netflix_df.loc[
          netflix_df["type"] == "TV Show",
          "tv_seasons"
      ].isnull().sum())


# 10. Save cleaned dataset

netflix_df["date_added"] = netflix_df["date_added"].dt.strftime("%Y-%m-%d")

output_path = OUTPUT_DIR / "netflix_cleaned.csv"

netflix_df.to_csv(output_path, index=False)


# 11. Update SQLite database

netflix_df.to_sql(
    "netflix_titles",
    conn,
    if_exists="replace",
    index=False
)

conn.commit()

print("\nCleaned Dataset Saved:", output_path)

print("SQLite Database Updated Successfully!")

print("\nFinal Dataset Shape:", netflix_df.shape)

print("Final Duplicate Records:", netflix_df.duplicated().sum())

print("\nFirst 5 Cleaned Records:")
print(netflix_df.head())


# 12. Close database connection

conn.close()

print("\n" + "=" * 50)
print("DATA PREPROCESSING COMPLETED SUCCESSFULLY!")
print("=" * 50)
