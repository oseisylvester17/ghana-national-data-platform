
SELECT
    country_code,
    year,
    value AS primary_school_enrolment_percentage,
    source,
    indicator_code

FROM {{ source('ghana_warehouse', 'school_enrolment') }}
