-- Movies
SELECT show_id, title, release_year
FROM netflix_titles
WHERE type = 'Movie'
ORDER BY release_year DESC;

-- TV shows
SELECT show_id, title, release_year
FROM netflix_titles
WHERE type = 'TV Show'
ORDER BY release_year DESC;

-- Titles released after 2015
SELECT title, type, release_year
FROM netflix_titles
WHERE release_year > 2015
ORDER BY release_year DESC;

-- Titles with missing director information
SELECT title, type
FROM netflix_titles
WHERE director IS NULL OR TRIM(director) = '';

-- Search country text
SELECT title, country
FROM netflix_titles
WHERE country LIKE '%India%';
