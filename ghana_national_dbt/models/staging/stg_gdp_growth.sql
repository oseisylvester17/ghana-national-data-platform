
SELECT
    country_code,
    year,
    value AS gdp_growth_percentage,
    source,
    indicator_code

FROM {{ source('ghana_warehouse', 'gdp_growth') }}
