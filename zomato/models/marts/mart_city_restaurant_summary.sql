SELECT
    city,
    COUNT(*) AS total_restaurants,
    COUNT(rating) AS rated_restaurants,
    ROUND(AVG(rating), 2) AS average_rating,
    ROUND(AVG(cost), 2) AS average_cost,
    MEDIAN(cost) AS median_cost
FROM {{ ref('stg_restaurants_etl') }}
GROUP BY city