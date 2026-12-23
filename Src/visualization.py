
# =====================================================
# PROJECT: NETFLIX CONTENT & TREND ANALYSIS
# FILE: visualization.py
# PURPOSE: Data Visualization using Matplotlib
# =====================================================


# 1. Import libraries

import pandas as pd
import sqlite3
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from pathlib import Path


# 2. Define project paths

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "Database" / "netflix.db"

CHART_DIR = BASE_DIR / "Output" / "Charts"

CHART_DIR.mkdir(parents=True, exist_ok=True)


# 3. Connect to SQLite database

conn = sqlite3.connect(DB_PATH)

cursor = conn.cursor()


print("=" * 60)
print("DATA VISUALIZATION STARTED")
print("=" * 60)


# 4. Movies vs TV Shows

print("\n1. CREATING CONTENT TYPE CHART")

cursor.execute("""
SELECT type, COUNT(*)
FROM netflix_titles
GROUP BY type;
""")

data = cursor.fetchall()

content_df = pd.DataFrame(
    data,
    columns=["Type", "Total Titles"]
)

fig, ax = plt.subplots(figsize=(8, 5))

ax.bar(
    content_df["Type"],
    content_df["Total Titles"]
)

ax.set_title("Netflix Movies vs TV Shows")

ax.set_xlabel("Content Type")

ax.set_ylabel("Number of Titles")

fig.tight_layout()

fig.savefig(
    CHART_DIR / "01_content_type.png",
    dpi=200
)

plt.close(fig)


# 5. Release year trend

print("\n2. CREATING RELEASE YEAR CHART")

cursor.execute("""
SELECT release_year, COUNT(*)
FROM netflix_titles
WHERE release_year >= 2000
GROUP BY release_year
ORDER BY release_year;
""")

data = cursor.fetchall()

year_df = pd.DataFrame(
    data,
    columns=["Release Year", "Total Titles"]
)

fig, ax = plt.subplots(figsize=(10, 5))

ax.plot(
    year_df["Release Year"],
    year_df["Total Titles"],
    marker="o"
)

ax.set_title("Netflix Titles by Release Year")

ax.set_xlabel("Release Year")

ax.set_ylabel("Number of Titles")

ax.grid(True, alpha=0.3)

fig.tight_layout()

fig.savefig(
    CHART_DIR / "02_release_year_trend.png",
    dpi=200
)

plt.close(fig)


# 6. Titles added by year

print("\n3. CREATING TITLES ADDED CHART")

cursor.execute("""
SELECT date_added_year, COUNT(*)
FROM netflix_titles
WHERE date_added_year IS NOT NULL
GROUP BY date_added_year
ORDER BY date_added_year;
""")

data = cursor.fetchall()

added_df = pd.DataFrame(
    data,
    columns=["Year Added", "Total Titles"]
)

fig, ax = plt.subplots(figsize=(9, 5))

ax.bar(
    added_df["Year Added"].astype(str),
    added_df["Total Titles"]
)

ax.set_title("Netflix Titles Added by Year")

ax.set_xlabel("Year Added")

ax.set_ylabel("Number of Titles")

ax.tick_params(axis="x", rotation=45)

fig.tight_layout()

fig.savefig(
    CHART_DIR / "03_titles_added_by_year.png",
    dpi=200
)

plt.close(fig)


# 7. Top 10 countries

print("\n4. CREATING COUNTRY-WISE CHART")

cursor.execute("""
SELECT country
FROM netflix_titles
WHERE country IS NOT NULL;
""")

data = cursor.fetchall()

country_list = []

for row in data:

    for country in row[0].split(","):

        country_list.append(country.strip())


country_series = pd.Series(
    country_list
).value_counts().head(10)

fig, ax = plt.subplots(figsize=(10, 6))

ax.barh(
    country_series.index[::-1],
    country_series.values[::-1]
)

ax.set_title("Top 10 Countries by Netflix Titles")

ax.set_xlabel("Number of Titles")

fig.tight_layout()

fig.savefig(
    CHART_DIR / "04_top_countries.png",
    dpi=200
)

plt.close(fig)


# 8. Top 10 genres

print("\n5. CREATING GENRE CHART")

cursor.execute("""
SELECT listed_in
FROM netflix_titles
WHERE listed_in IS NOT NULL;
""")

data = cursor.fetchall()

genre_list = []

for row in data:

    for genre in row[0].split(","):

        genre_list.append(genre.strip())


genre_series = pd.Series(
    genre_list
).value_counts().head(10)

fig, ax = plt.subplots(figsize=(10, 6))

ax.barh(
    genre_series.index[::-1],
    genre_series.values[::-1]
)

ax.set_title("Top 10 Netflix Genres")

ax.set_xlabel("Number of Titles")

fig.tight_layout()

fig.savefig(
    CHART_DIR / "05_top_genres.png",
    dpi=200
)

plt.close(fig)


# 9. Content ratings

print("\n6. CREATING CONTENT RATINGS CHART")

cursor.execute("""
SELECT COALESCE(rating, 'Unknown'), COUNT(*)
FROM netflix_titles
GROUP BY rating
ORDER BY COUNT(*) DESC
LIMIT 10;
""")

data = cursor.fetchall()

rating_df = pd.DataFrame(
    data,
    columns=["Rating", "Total Titles"]
)

fig, ax = plt.subplots(figsize=(9, 6))

ax.barh(
    rating_df["Rating"].astype(str)[::-1],
    rating_df["Total Titles"].values[::-1]
)

ax.set_title("Netflix Content Ratings")

ax.set_xlabel("Number of Titles")

fig.tight_layout()

fig.savefig(
    CHART_DIR / "06_content_ratings.png",
    dpi=200
)

plt.close(fig)


# 10. Movie duration distribution

print("\n7. CREATING MOVIE DURATION CHART")

cursor.execute("""
SELECT movie_duration_min
FROM netflix_titles
WHERE type = 'Movie'
AND movie_duration_min IS NOT NULL;
""")

data = cursor.fetchall()

movie_duration = [
    row[0] for row in data
]

fig, ax = plt.subplots(figsize=(9, 5))

ax.hist(
    movie_duration,
    bins=25,
    edgecolor="black"
)

ax.set_title("Distribution of Movie Durations")

ax.set_xlabel("Duration in Minutes")

ax.set_ylabel("Number of Movies")

fig.tight_layout()

fig.savefig(
    CHART_DIR / "07_movie_duration.png",
    dpi=200
)

plt.close(fig)


# 11. TV show seasons

print("\n8. CREATING TV SHOW SEASONS CHART")

cursor.execute("""
SELECT tv_seasons, COUNT(*)
FROM netflix_titles
WHERE type = 'TV Show'
AND tv_seasons IS NOT NULL
GROUP BY tv_seasons
ORDER BY tv_seasons;
""")

data = cursor.fetchall()

season_df = pd.DataFrame(
    data,
    columns=["Seasons", "Total Shows"]
)

fig, ax = plt.subplots(figsize=(9, 5))

ax.bar(
    season_df["Seasons"].astype(str),
    season_df["Total Shows"]
)

ax.set_title("TV Shows by Number of Seasons")

ax.set_xlabel("Number of Seasons")

ax.set_ylabel("Number of TV Shows")

fig.tight_layout()

fig.savefig(
    CHART_DIR / "08_tv_show_seasons.png",
    dpi=200
)

plt.close(fig)


# 12. Close database connection

conn.close()


print("\nAll Charts Saved Successfully!")

print("Chart Location:", CHART_DIR)


print("\n" + "=" * 60)
print("DATA VISUALIZATION COMPLETED SUCCESSFULLY!")
print("=" * 60)
