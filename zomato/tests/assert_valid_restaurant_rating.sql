SELECT
    restaurant_id,
    rating
FROM {{ ref('stg_restaurants_etl') }}
WHERE rating < 0
   OR rating > 5