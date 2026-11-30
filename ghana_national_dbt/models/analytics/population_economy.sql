SELECT
    p.country_code,
    p.year,
    p.population,
    g.gdp_growth_percentage

FROM {{ ref('stg_population') }} AS p

LEFT JOIN {{ ref('stg_gdp_growth') }} AS g
    ON p.country_code = g.country_code
    AND p.year = g.year
