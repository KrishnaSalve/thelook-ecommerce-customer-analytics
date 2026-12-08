select 'events' as tbl, count(*) as row, min(created_at) as first_dt, max(created_at) as last_dt from `bigquery-public-data.thelook_ecommerce.events`
UNION ALL
SELECT 'users', count(*), min(created_at), max(created_at) from `bigquery-public-data.thelook_ecommerce.users`
UNION ALL
SELECT 'orders', count(*), min(created_at), max(created_at) from bigquery-public-data.thelook_ecommerce.orders
UNION ALL
select 'order_items', count(*), min(created_at), max(created_At) from bigquery-public-data.thelook_ecommerce.order_items
order by tbl;


select event_type, count(*) as events, count(DISTINCT(user_id)) as users from
bigquery-public-data.thelook_ecommerce.events
group by event_type
order by events desc;


select traffic_source, count(*) as users from bigquery-public-data.thelook_ecommerce.users
group by traffic_source
order by users desc;


select count(*) as order_item_rows, count(distinct order_id) as orders, count(distinct user_id) as purchasers, round(sum(sale_price), 2) as total_revenue
from bigquery-public-data.thelook_ecommerce.order_items
where status not in ('Cancelled', 'Returned');


select count(distinct if(event_type = 'product', user_id, NULL)) as s1_product_viewers,
count(distinct if(event_type = 'cart', user_id, NULL)) as s2_cart_users,
count(distinct if(event_type = 'purchase', user_id, NULL)) as s3_purchase_users
from bigquery-public-data.thelook_ecommerce.events;


select count(distinct if(event_type = 'product', session_id, NULL)) as product_sessions,
count(distinct if(event_type = 'cart', session_id, NULL)) as cart_sessions,
count(distinct if(event_type = 'purchase', session_id, NULL)) as purchase_sessions
from bigquery-public-data.thelook_ecommerce.events;
