
# =====================================================
# PROJECT: NETFLIX CONTENT & TREND ANALYSIS
# FILE: eda_analysis.py
# PURPOSE: Exploratory Data Analysis
# =====================================================


# 1. Import libraries

import pandas as pd
import numpy as np
import sqlite3
from pathlib import Path


# 2. Define project paths

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "Database" / "netflix.db"

OUTPUT_DIR = BASE_DIR / "Output"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# 3. Connect to SQLite database

conn = sqlite3.connect(DB_PATH)

cursor = conn.cursor()


print("=" * 60)
print("EXPLORATORY DATA ANALYSIS STARTED")
print("=" * 60)


# 4. Calculate total titles

print("\n1. TOTAL TITLES")

cursor.execute("""
SELECT COUNT(*)
FROM netflix_titles;
""")

total_titles = cursor.fetchone()[0]

print("Total Titles:", total_titles)


# 5. Analyze movies and TV shows

print("\n2. MOVIES VS TV SHOWS")

cursor.execute("""
SELECT type, COUNT(*)
FROM netflix_titles
GROUP BY type
ORDER BY COUNT(*) DESC;
""")

content_data = cursor.fetchall()

content_df = pd.DataFrame(
    content_data,
    columns=["Type", "Total Titles"]
)

print(content_df)


# 6. Analyze release years

print("\n3. RELEASE YEAR ANALYSIS")

cursor.execute("""
SELECT release_year, COUNT(*)
FROM netflix_titles
WHERE release_year IS NOT NULL
GROUP BY release_year
ORDER BY release_year;
""")

year_data = cursor.fetchall()

year_df = pd.DataFrame(
    year_data,
    columns=["Release Year", "Total Titles"]
)

print(year_df.tail(10))


# 7. Analyze content ratings

print("\n4. CONTENT RATINGS")

cursor.execute("""
SELECT rating, COUNT(*)
FROM netflix_titles
GROUP BY rating
ORDER BY COUNT(*) DESC;
""")

rating_data = cursor.fetchall()

rating_df = pd.DataFrame(
    rating_data,
    columns=["Rating", "Total Titles"]
)

print(rating_df.head(10))


# 8. Analyze movie duration

print("\n5. MOVIE DURATION ANALYSIS")

cursor.execute("""
SELECT movie_duration_min
FROM netflix_titles
WHERE type = 'Movie'
AND movie_duration_min IS NOT NULL;
""")

movie_data = cursor.fetchall()

movie_duration = pd.Series(
    [row[0] for row in movie_data],
    dtype="float64"
)

print("Average Movie Duration:", movie_duration.mean())

print("Median Movie Duration:", movie_duration.median())

print("Maximum Movie Duration:", movie_duration.max())

print("Minimum Movie Duration:", movie_duration.min())


# 9. Analyze TV show seasons

print("\n6. TV SHOW SEASON ANALYSIS")

cursor.execute("""
SELECT tv_seasons, COUNT(*)
FROM netflix_titles
WHERE type = 'TV Show'
AND tv_seasons IS NOT NULL
GROUP BY tv_seasons
ORDER BY tv_seasons;
""")

season_data = cursor.fetchall()

season_df = pd.DataFrame(
    season_data,
    columns=["Seasons", "Total Shows"]
)

print(season_df)


# 10. Analyze country-wise content

print("\n7. COUNTRY-WISE CONTENT")

cursor.execute("""
SELECT country
FROM netflix_titles
WHERE country IS NOT NULL;
""")

country_data = cursor.fetchall()

country_list = []

for row in country_data:

    countries = row[0].split(",")

    for country in countries:

        country_list.append(country.strip())


country_df = pd.Series(
    country_list
).value_counts().head(10)

print(country_df)


# 11. Analyze genre distribution

print("\n8. GENRE ANALYSIS")

cursor.execute("""
SELECT listed_in
FROM netflix_titles
WHERE listed_in IS NOT NULL;
""")

genre_data = cursor.fetchall()

genre_list = []

for row in genre_data:

    genres = row[0].split(",")

    for genre in genres:

        genre_list.append(genre.strip())


genre_df = pd.Series(
    genre_list
).value_counts().head(10)

print(genre_df)


# 12. Analyze titles added by year

print("\n9. TITLES ADDED BY YEAR")

cursor.execute("""
SELECT date_added_year, COUNT(*)
FROM netflix_titles
WHERE date_added_year IS NOT NULL
GROUP BY date_added_year
ORDER BY date_added_year;
""")

added_year_data = cursor.fetchall()

added_year_df = pd.DataFrame(
    added_year_data,
    columns=["Year Added", "Total Titles"]
)

print(added_year_df)


# 13. Perform NumPy statistical analysis

print("\n10. NUMPY STATISTICAL ANALYSIS")

cursor.execute("""
SELECT release_year
FROM netflix_titles
WHERE release_year IS NOT NULL;
""")

release_year_data = cursor.fetchall()

release_years = np.array(
    [row[0] for row in release_year_data],
    dtype=float
)

print("Average Release Year:", np.mean(release_years))

print("Median Release Year:", np.median(release_years))

print("Standard Deviation:", np.std(release_years))


# 14. Save analysis results

print("\n11. SAVING ANALYSIS RESULTS")

content_df.to_csv(
    OUTPUT_DIR / "content_type.csv",
    index=False
)

year_df.to_csv(
    OUTPUT_DIR / "titles_by_release_year.csv",
    index=False
)

rating_df.to_csv(
    OUTPUT_DIR / "content_ratings.csv",
    index=False
)

season_df.to_csv(
    OUTPUT_DIR / "tv_show_seasons.csv",
    index=False
)

added_year_df.to_csv(
    OUTPUT_DIR / "titles_added_by_year.csv",
    index=False
)

country_df.rename_axis(
    "Country"
).reset_index(
    name="Total Titles"
).to_csv(
    OUTPUT_DIR / "top_countries.csv",
    index=False
)

genre_df.rename_axis(
    "Genre"
).reset_index(
    name="Total Titles"
).to_csv(
    OUTPUT_DIR / "top_genres.csv",
    index=False
)

print("Analysis Files Saved Successfully!")


# 15. Close database connection

conn.close()


print("\n" + "=" * 60)
print("EXPLORATORY DATA ANALYSIS COMPLETED SUCCESSFULLY!")
print("=" * 60)
