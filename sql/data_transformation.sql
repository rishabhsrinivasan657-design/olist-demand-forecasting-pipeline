-- 1. Identify top 5 product categories by total sales volume
-- (This is just an exploratory query for us to see what to forecast)
SELECT 
    pt.product_category_name_english,
    COUNT(oi.product_id) as total_items_sold,
    SUM(oi.price) as total_revenue
FROM olist_orders_dataset o
JOIN olist_order_items_dataset oi ON o.order_id = oi.order_id
JOIN olist_products_dataset p ON oi.product_id = p.product_id
LEFT JOIN product_category_name_translation pt ON p.product_category_name = pt.product_category_name
WHERE o.order_status IN ('delivered', 'shipped', 'invoiced')
GROUP BY pt.product_category_name_english
ORDER BY total_items_sold DESC
LIMIT 5;

-- 2. Create a materialized view (or table) containing the aggregated daily time series
-- We will use this clean table to feed into our Prophet Python model
DROP TABLE IF EXISTS daily_sales_by_category;

CREATE TABLE daily_sales_by_category AS
SELECT 
    DATE(o.order_purchase_timestamp) as sales_date,
    pt.product_category_name_english as category,
    COUNT(oi.product_id) as items_sold,
    SUM(oi.price) as revenue
FROM olist_orders_dataset o
JOIN olist_order_items_dataset oi ON o.order_id = oi.order_id
JOIN olist_products_dataset p ON oi.product_id = p.product_id
JOIN product_category_name_translation pt ON p.product_category_name = pt.product_category_name
WHERE o.order_status IN ('delivered', 'shipped', 'invoiced')
  AND pt.product_category_name_english IS NOT NULL
GROUP BY DATE(o.order_purchase_timestamp), pt.product_category_name_english
ORDER BY sales_date ASC;

-- Create indexes to make querying faster
CREATE INDEX idx_sales_date ON daily_sales_by_category(sales_date);
CREATE INDEX idx_category ON daily_sales_by_category(category);
