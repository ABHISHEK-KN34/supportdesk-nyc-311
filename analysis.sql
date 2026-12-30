-- Compare the workload and the share of measurable closures taking over 48 hours.
-- Exactly 48 hours counts as within the benchmark.
SELECT complaint_type,
       COUNT(*) AS requests,
       COUNT(hours_to_close) AS measured,
       COUNT(*) - COUNT(hours_to_close) AS unmeasured,
       SUM(CASE WHEN hours_to_close > 48 THEN 1 ELSE 0 END) AS over_48h,
       ROUND(100.0 * SUM(CASE WHEN hours_to_close > 48 THEN 1 ELSE 0 END)
             / NULLIF(COUNT(hours_to_close), 0), 1) AS over_48h_pct
FROM tickets
GROUP BY complaint_type
ORDER BY over_48h DESC, requests DESC, complaint_type;
