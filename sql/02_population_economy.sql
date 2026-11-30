-- =========================================
-- GHANA NATIONAL DATA PLATFORM
-- ANALYTICS: POPULATION AND ECONOMY
-- =========================================

CREATE TABLE IF NOT EXISTS analytics.population_economy AS

SELECT
    p.country_code,
    p.year,
    p.value AS population,
    g.value AS gdp_growth_percentage

FROM staging.population AS p

LEFT JOIN staging.gdp_growth AS g
    ON p.country_code = g.country_code
    AND p.year = g.year

ORDER BY p.year;
