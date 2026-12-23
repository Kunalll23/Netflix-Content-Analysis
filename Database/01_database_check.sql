-- Check tables
SELECT name FROM sqlite_master WHERE type = 'table';

-- Count records
SELECT COUNT(*) AS total_titles FROM netflix_titles;

-- Preview records
SELECT * FROM netflix_titles LIMIT 10;

-- Check content types
SELECT DISTINCT type FROM netflix_titles;
