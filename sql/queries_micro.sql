-- Pareto top 25 HSN by value
WITH hsn_totals AS (
  SELECT hsn_code, SUM(total_value_inr) AS val
  FROM shipments
  GROUP BY hsn_code
),
ranked AS (
  SELECT hsn_code, val, ROW_NUMBER() OVER (ORDER BY val DESC) AS rn
  FROM hsn_totals
),
top25 AS (
  SELECT hsn_code, val FROM ranked WHERE rn <= 25
),
others AS (
  SELECT 'OTHERS' AS hsn_code, SUM(val) AS val FROM ranked WHERE rn > 25
)
SELECT * FROM top25
UNION ALL
SELECT * FROM others
ORDER BY val DESC;

-- Model level unit economics
SELECT model_number, model_name, SUBSTR(date_of_shipment,1,4) AS yr,
       SUM(quantity) AS total_qty, AVG(landed_cost_per_unit_inr) AS avg_landed_cost_per_unit
FROM shipments
GROUP BY model_number, model_name, yr
ORDER BY model_number, yr;
