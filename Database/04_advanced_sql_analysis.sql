-- Release years with more than 100 titles
SELECT release_year, COUNT(*) AS title_count
FROM netflix_titles
WHERE release_year IS NOT NULL
GROUP BY release_year
HAVING COUNT(*) > 100
ORDER BY title_count DESC;

-- CASE: group release years into periods
SELECT CASE
         WHEN release_year < 2000 THEN 'Before 2000'
         WHEN release_year BETWEEN 2000 AND 2009 THEN '2000-2009'
         WHEN release_year BETWEEN 2010 AND 2019 THEN '2010-2019'
         ELSE '2020 onward'
       END AS release_period,
       COUNT(*) AS title_count
FROM netflix_titles
WHERE release_year IS NOT NULL
GROUP BY release_period
ORDER BY release_period;

-- CTE: top 10 release years
WITH yearly AS (
    SELECT release_year, COUNT(*) AS title_count
    FROM netflix_titles
    WHERE release_year IS NOT NULL
    GROUP BY release_year
)
SELECT * FROM yearly ORDER BY title_count DESC LIMIT 10;

-- Subquery: titles from the most common release year
SELECT title, type, release_year
FROM netflix_titles
WHERE release_year = (
    SELECT release_year
    FROM netflix_titles
    WHERE release_year IS NOT NULL
    GROUP BY release_year
    ORDER BY COUNT(*) DESC
    LIMIT 1
);

-- Window function: rank years by number of titles
WITH yearly AS (
    SELECT release_year, COUNT(*) AS title_count
    FROM netflix_titles
    WHERE release_year IS NOT NULL
    GROUP BY release_year
)
SELECT release_year, title_count,
       RANK() OVER (ORDER BY title_count DESC) AS year_rank
FROM yearly
ORDER BY year_rank;
