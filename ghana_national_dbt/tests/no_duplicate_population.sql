SELECT
    country_code,
    year,
    COUNT(*) AS duplicate_count

FROM {{ ref('stg_population') }}

GROUP BY
    country_code,
    year

HAVING COUNT(*) > 1
