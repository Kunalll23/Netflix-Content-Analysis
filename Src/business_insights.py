
# =====================================================
# PROJECT: NETFLIX CONTENT & TREND ANALYSIS
# FILE: business_insights.py
# PURPOSE: Business Insights and Final Report
# =====================================================


# 1. Import libraries

import pandas as pd
import sqlite3
from pathlib import Path


# 2. Define project paths

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "Database" / "netflix.db"

OUTPUT_DIR = BASE_DIR / "Output"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# 3. Connect to database

conn = sqlite3.connect(DB_PATH)

print("\n" + "=" * 50)
print("NETFLIX BUSINESS INSIGHTS")
print("=" * 50)


# 4. Total content

total_titles = pd.read_sql_query(
    "SELECT COUNT(*) AS total FROM netflix_titles",
    conn
).iloc[0, 0]

print("\n1. Total Titles:", total_titles)


# 5. Movies vs TV Shows

content = pd.read_sql_query("""
SELECT type, COUNT(*) AS total
FROM netflix_titles
GROUP BY type
ORDER BY total DESC
""", conn)

print("\n2. Movies vs TV Shows")
print(content)


# 6. Top 5 Countries

countries = pd.read_sql_query("""
SELECT country
FROM netflix_titles
WHERE country IS NOT NULL
""", conn)

country_list = countries["country"].str.split(",").explode().str.strip()

top_countries = country_list.value_counts().head(5)

print("\n3. Top 5 Countries")
print(top_countries)


# 7. Top 5 Genres

genres = pd.read_sql_query("""
SELECT listed_in
FROM netflix_titles
WHERE listed_in IS NOT NULL
""", conn)

genre_list = genres["listed_in"].str.split(",").explode().str.strip()

top_genres = genre_list.value_counts().head(5)

print("\n4. Top 5 Genres")
print(top_genres)


# 8. Most common release year

release_year = pd.read_sql_query("""
SELECT release_year, COUNT(*) AS total
FROM netflix_titles
WHERE release_year IS NOT NULL
GROUP BY release_year
ORDER BY total DESC
LIMIT 1
""", conn)

print("\n5. Most Common Release Year")
print(release_year)


# 9. Top 5 Content Ratings

ratings = pd.read_sql_query("""
SELECT rating, COUNT(*) AS total
FROM netflix_titles
WHERE rating IS NOT NULL
GROUP BY rating
ORDER BY total DESC
LIMIT 5
""", conn)

print("\n6. Top 5 Content Ratings")
print(ratings)


# 10. Movie duration analysis

duration = pd.read_sql_query("""
SELECT
    ROUND(AVG(movie_duration_min), 2) AS average_duration,
    MIN(movie_duration_min) AS minimum_duration,
    MAX(movie_duration_min) AS maximum_duration
FROM netflix_titles
WHERE type = 'Movie'
AND movie_duration_min IS NOT NULL
""", conn)

print("\n7. Movie Duration")
print(duration)


# 11. TV Show seasons analysis

seasons = pd.read_sql_query("""
SELECT
    ROUND(AVG(tv_seasons), 2) AS average_seasons,
    MAX(tv_seasons) AS maximum_seasons
FROM netflix_titles
WHERE type = 'TV Show'
AND tv_seasons IS NOT NULL
""", conn)

print("\n8. TV Show Seasons")
print(seasons)


# 12. Most titles added in a year

added_year = pd.read_sql_query("""
SELECT date_added_year, COUNT(*) AS total
FROM netflix_titles
WHERE date_added_year IS NOT NULL
GROUP BY date_added_year
ORDER BY total DESC
LIMIT 1
""", conn)

print("\n9. Most Titles Added in a Year")
print(added_year)


# 13. Generate final business insights report

report = f"""
==================================================
NETFLIX CONTENT & TREND ANALYSIS
==================================================

1. TOTAL CONTENT

Total Titles: {total_titles}


2. MOVIES VS TV SHOWS

{content.to_string(index=False)}


3. TOP 5 COUNTRIES

{top_countries.to_string()}


4. TOP 5 GENRES

{top_genres.to_string()}


5. MOST COMMON RELEASE YEAR

{release_year.to_string(index=False)}


6. TOP 5 CONTENT RATINGS

{ratings.to_string(index=False)}


7. MOVIE DURATION

{duration.to_string(index=False)}


8. TV SHOW SEASONS

{seasons.to_string(index=False)}


9. MOST TITLES ADDED IN A YEAR

{added_year.to_string(index=False)}


10. ANALYSIS NOTES

- Country and genre counts are multi-label counts.
- A title can belong to multiple countries or genres.
- The dataset represents a historical snapshot.
- These patterns do not prove the reasons behind
  Netflix's content decisions.

==================================================
END OF REPORT
==================================================
"""


# 14. Save report

output_path = OUTPUT_DIR / "analysis_summary.txt"

with open(output_path, "w", encoding="utf-8") as file:
    file.write(report)


print("\n" + "=" * 50)
print("BUSINESS INSIGHTS REPORT")
print("=" * 50)

print(report)

print("\nReport Saved Successfully!")
print("File Location:", output_path)


# 15. Close database connection

conn.close()

print("\nDatabase connection closed.")
print("Analysis Completed Successfully!")
