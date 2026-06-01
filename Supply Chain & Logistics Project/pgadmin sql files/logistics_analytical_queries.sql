--Query 1: Warehouse Efficiency & Bottleneck Analysis
--Which distribution center takes the longest time to process and ship out items after an order is placed?
--Concepts used: AVG(), date subtraction, arithmetic groupings, and descriptive aliasing

SELECT
   w.location AS warehouse_location,
   COUNT(f.shipment_id) AS total_shipment_handled,
   ROUND(AVG(EXTRACT(DAY FROM (f.ship_date - f.order_date))) ::NUMERIC, 2)
   AS avg_days_to_ship, 
   SUM(f.quantity_shipped) AS total_units_moved 
FROM fact_shipments f
JOIN dim_warehouses w ON f.warehouse_id = w.warehouse_id
GROUP BY w.location
ORDER BY avg_days_to_ship DESC;
  

--Query 2: Carrier Financial and Delivery Performance (CTE)
--The Business Question: Which shipping carrier costs the company the most per mile, and how long does it take them to complete a delivery?
-- Concepts used: Common Table Expressions (CTEs) to isolate shipping math, multiple table joins, and complex business calculations.

WITH carrier_metrics AS (
    SELECT 
        c.carrier_name,
        f.distance_miles,
        f.quantity_shipped,
        (f.distance_miles * c.base_rate_per_mile) AS estimated_shipping_cost,
        EXTRACT(DAY FROM (f.delivery_date - f.ship_date)) AS transit_days
    FROM fact_shipments f
    JOIN dim_carriers c ON f.carrier_id = c.carrier_id
)
SELECT 
    carrier_name,
    COUNT(*) AS total_deliveries,
    ROUND(AVG(transit_days)::NUMERIC, 1) AS avg_transit_days,
    ROUND(SUM(estimated_shipping_cost)::NUMERIC, 2) AS total_carrier_spend,
    ROUND(AVG(estimated_shipping_cost)::NUMERIC, 2) AS avg_cost_per_trip
FROM carrier_metrics
GROUP BY carrier_name
ORDER BY total_carrier_spend DESC;



--Query 3: Monthly Shipping Volume Trends (Window Functions)
--The Business Question: What is our month-over-month volume trend, and how does each month stack up cumulatively across the year?
--Concepts used: Window Functions (SUM() OVER) and date truncation. 

WITH monthly_volume AS (
    SELECT 
        DATE_TRUNC('month', order_date) AS order_month,
        COUNT(shipment_id) AS monthly_shipment_count,
        SUM(quantity_shipped) AS monthly_units_shipped
    FROM fact_shipments
    GROUP BY DATE_TRUNC('month', order_date)
)
SELECT 
    TO_CHAR(order_month, 'YYYY-MM') AS display_month,
    monthly_shipment_count,
    -- Running Total Window Function
    SUM(monthly_shipment_count) OVER (ORDER BY order_month) AS running_total_shipments,
    monthly_units_shipped,
    SUM(monthly_units_shipped) OVER (ORDER BY order_month) AS running_total_units
FROM monthly_volume
ORDER BY order_month;























