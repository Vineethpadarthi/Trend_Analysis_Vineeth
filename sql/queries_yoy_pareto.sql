WITH yearly AS (
  SELECT
    strftime('%Y', date_of_shipment) AS year,
    SUM(total_value_inr) AS total_value,
    SUM(duty_paid_inr) AS duty_paid,
    SUM(grand_total_inr) AS grand_total
  FROM shipments
  GROUP BY 1
)
SELECT
  year,
  total_value,
  LAG(total_value) OVER (ORDER BY year) AS prev_total_value,
  CASE WHEN LAG(total_value) OVER (ORDER BY year) IS NULL THEN NULL
       ELSE (total_value - LAG(total_value) OVER (ORDER BY year)) / LAG(total_value) OVER (ORDER BY year) * 100
  END AS yoy_total_value_pct,
  duty_paid,
  CASE WHEN LAG(duty_paid) OVER (ORDER BY year) IS NULL THEN NULL
       ELSE (duty_paid - LAG(duty_paid) OVER (ORDER BY year)) / LAG(duty_paid) OVER (ORDER BY year) * 100
  END AS yoy_duty_paid_pct,
  grand_total
FROM yearly
ORDER BY year;
