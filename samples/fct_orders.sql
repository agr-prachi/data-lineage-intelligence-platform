SELECT
    o.order_id,
    o.amount - o.discount AS order_revenue,
    c.customer_id
FROM stg_orders o
JOIN dim_customers c
  ON o.customer_id = c.customer_id