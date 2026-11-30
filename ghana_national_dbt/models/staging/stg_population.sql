
SELECT
    country_code,
    year,
    value AS population,
    source,
    indicator_code

FROM {{ source('ghana_warehouse', 'population') }}
