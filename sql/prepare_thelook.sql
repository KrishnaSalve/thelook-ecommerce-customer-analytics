-- Funnel By Channel (session level)
SELECT 
  u.traffic_source as Channel,
  COUNT(DISTINCT IF(e.event_type = 'product', e.session_id, NULL)) AS product_sessions,
  COUNT(DISTINCT IF(e.event_type = 'cart', e.session_id, NULL)) AS cart_sessions,
  COUNT(DISTINCT IF(e.event_type = 'purchase', e.session_id, NULL)) AS purchase_sessions
FROM `bigquery-public-data.thelook_ecommerce.events` e 
JOIN `bigquery-public-data.thelook_ecommerce.users` u on e.user_id = u.id
GROUP BY Channel
ORDER BY product_sessions DESC;


-- Cohort Retention
WITH first_order AS (
  SELECT user_id, DATE_TRUNC(DATE(MIN(created_at)), MONTH) AS cohort_month
  FROM `bigquery-public-data.thelook_ecommerce.order_items`
  WHERE status NOT IN ('Cancelled', 'Returned')
  GROUP BY user_id
),
activity as (
  SELECT DISTINCT user_id, DATE_TRUNC(DATE(created_at), MONTH) AS order_month
  FROM `bigquery-public-data.thelook_ecommerce.order_items`
  WHERE status NOT IN ('Cancelled', 'Returned')
)
SELECT
  f.cohort_month,
  DATE_DIFF(a.order_month, f.cohort_month, MONTH) AS month_offset,
  COUNT(DISTINCT a.user_id) AS active_users
FROM first_order f
JOIN activity a ON f.user_id = a.user_id
GROUP BY cohort_month, month_offset
ORDER BY cohort_month, month_offset;


-- LTV per Customer
WITH first_order AS (
  SELECT user_id, DATE_TRUNC(DATE(MIN(created_at)), MONTH) AS cohort_month
  FROM `bigquery-public-data.thelook_ecommerce.order_items`
  WHERE status NOT IN ('Cancelled', 'Returned')
  GROUP BY user_id
)
SELECT
  u.id AS user_id,
  u.traffic_source AS Channel,
  fo.cohort_month,
  COUNT(DISTINCT oi.order_id) AS orders,
  ROUND(SUM(oi.sale_price), 2) AS LTV_Revenue
FROM `bigquery-public-data.thelook_ecommerce.users` u
JOIN `bigquery-public-data.thelook_ecommerce.order_items` oi ON oi.user_id = u.id
JOIN first_order fo ON fo.user_id = u.id
WHERE oi.status NOT IN ('Cancelled', 'Returned')
GROUP BY u.id, u.traffic_source, fo.cohort_month;


-- Channel Summary (CAC / LTV / Ratio)
WITH per_user AS (
  SELECT
    u.id AS user_id,
    u.traffic_source AS Channel,
    COALESCE(SUM(IF(oi.status NOT IN ('Cancelled', 'Returned'), oi.sale_price, 0)), 0) AS  Revenue
  FROM `bigquery-public-data.thelook_ecommerce.users` u
  LEFT JOIN `bigquery-public-data.thelook_ecommerce.order_items` oi ON oi.user_id = u.id 
  GROUP BY u.id, u.traffic_source 
)
SELECT
  Channel,
  COUNT(*) AS customer_acquired,
  COUNTIF(revenue > 0) AS purchasers,
  ROUND(SUM(revenue), 2) AS revenue,
  ROUND(SUM(revenue) / COUNT(*), 2) AS LTV_per_acquired,
  CASE channel WHEN 'Search' THEN 8 
               WHEN 'Display' THEN 12
               WHEN 'Facebook' THEN 10
               WHEN 'Email' THEN 2
               WHEN 'Organic' THEN 1
            ELSE 5
            END AS Modelled_CAC,
  ROUND((SUM(revenue) / COUNT(*)) / (CASE Channel WHEN 'Search' THEN 8
                                                 WHEN 'Display' THEN 12
                                                 WHEN 'Facebook' THEN 10
                                                 WHEN 'Email' THEN 2
                                                 WHEN 'Organic' THEN 1
                                              ELSE 5
                                              END), 2) AS LTV_CAC_Ratio
  FROM per_user
  GROUP BY Channel 
  ORDER BY Revenue DESC;




