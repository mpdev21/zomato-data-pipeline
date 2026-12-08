WITH source_count AS (
    SELECT COUNT(*) AS total
    FROM {{ source('raw', 'restaurants_etl') }}
),

mart_count AS (
    SELECT SUM(total_restaurants) AS total
    FROM {{ ref('mart_city_restaurant_summary') }}
)

SELECT
    s.total AS source_total,
    m.total AS mart_total
FROM source_count s
CROSS JOIN mart_count m
WHERE s.total <> COALESCE(m.total, 0)