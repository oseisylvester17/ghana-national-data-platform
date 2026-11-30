-- =========================================
-- GHANA NATIONAL DATA PLATFORM
-- STAGE 5: DATA QUALITY CHECKS
-- =========================================


-- 1. Check total records in each dataset

SELECT
    'population' AS dataset,
    COUNT(*) AS total_records
FROM staging.population

UNION ALL

SELECT
    'gdp_growth',
    COUNT(*)
FROM staging.gdp_growth

UNION ALL

SELECT
    'school_enrolment',
    COUNT(*)
FROM staging.school_enrolment;


-- 2. Check for missing values

SELECT
    'population' AS dataset,
    COUNT(*) AS missing_values
FROM staging.population
WHERE value IS NULL

UNION ALL

SELECT
    'gdp_growth',
    COUNT(*)
FROM staging.gdp_growth
WHERE value IS NULL

UNION ALL

SELECT
    'school_enrolment',
    COUNT(*)
FROM staging.school_enrolment
WHERE value IS NULL;


-- 3. Check for duplicate records

SELECT
    country_code,
    year,
    indicator_code,
    COUNT(*) AS duplicate_count
FROM staging.population
GROUP BY country_code, year, indicator_code
HAVING COUNT(*) > 1;


-- 4. Check the year coverage

SELECT
    'population' AS dataset,
    MIN(year) AS earliest_year,
    MAX(year) AS latest_year
FROM staging.population

UNION ALL

SELECT
    'gdp_growth',
    MIN(year),
    MAX(year)
FROM staging.gdp_growth

UNION ALL

SELECT
    'school_enrolment',
    MIN(year),
    MAX(year)
FROM staging.school_enrolment;


-- 5. Check duplicates across all three datasets

SELECT
    'population' AS dataset,
    COUNT(*) AS duplicate_groups
FROM (
    SELECT country_code, year, indicator_code
    FROM staging.population
    GROUP BY country_code, year, indicator_code
    HAVING COUNT(*) > 1
) AS duplicates

UNION ALL

SELECT
    'gdp_growth',
    COUNT(*)
FROM (
    SELECT country_code, year, indicator_code
    FROM staging.gdp_growth
    GROUP BY country_code, year, indicator_code
    HAVING COUNT(*) > 1
) AS duplicates

UNION ALL

SELECT
    'school_enrolment',
    COUNT(*)
FROM (
    SELECT country_code, year, indicator_code
    FROM staging.school_enrolment
    GROUP BY country_code, year, indicator_code
    HAVING COUNT(*) > 1
) AS duplicates;
