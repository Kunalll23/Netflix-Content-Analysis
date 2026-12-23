-- Count movies and TV shows
SELECT type, COUNT(*) AS title_count
FROM netflix_titles
GROUP BY type
ORDER BY title_count DESC;

-- Titles by release year
SELECT release_year, COUNT(*) AS title_count
FROM netflix_titles
GROUP BY release_year
ORDER BY release_year DESC;

-- Most common ratings
SELECT rating, COUNT(*) AS title_count
FROM netflix_titles
GROUP BY rating
ORDER BY title_count DESC;

-- Titles added by year (SQLite date format)
SELECT CAST(strftime('%Y', date_added) AS INTEGER) AS added_year,
       COUNT(*) AS title_count
FROM netflix_titles
WHERE date_added IS NOT NULL
GROUP BY added_year
ORDER BY added_year;

-- Content type by release year
SELECT type, release_year, COUNT(*) AS title_count
FROM netflix_titles
GROUP BY type, release_year
ORDER BY release_year, type;
