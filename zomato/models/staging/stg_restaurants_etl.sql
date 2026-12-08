SELECT
    id AS restaurant_id,
    name AS restaurant_name,
    city,
    rating,
    rating_count_min,
    cost_numeric AS cost,
    cuisine,
    lic_no,
    link,
    address,
    menu
FROM {{ source('raw', 'restaurants_etl') }}