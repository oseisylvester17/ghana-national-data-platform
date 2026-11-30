SELECT
    country_code,
    year,
    COUNT(*) AS duplicate_count

FROM {{ ref('population_education') }}

GROUP BY
    country_code,
    year

HAVING COUNT(*) > 1
