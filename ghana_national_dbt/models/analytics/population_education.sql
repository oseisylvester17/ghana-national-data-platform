SELECT
    p.country_code,
    p.year,
    p.population,
    e.primary_school_enrolment_percentage

FROM {{ ref('stg_population') }} AS p

LEFT JOIN {{ ref('stg_school_enrolment') }} AS e
    ON p.country_code = e.country_code
    AND p.year = e.year
