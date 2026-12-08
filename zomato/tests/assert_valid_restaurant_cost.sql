SELECT
    restaurant_id,
    cost
FROM {{ ref('stg_restaurants_etl') }}
WHERE cost < 0