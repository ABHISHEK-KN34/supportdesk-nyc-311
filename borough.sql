-- Count each missed collection once. Rank by volume and by long waits.
WITH counts AS (
 SELECT borough, COUNT(*) AS requests, COUNT(hours_to_close) AS measured,
        SUM(CASE WHEN hours_to_close > 48 THEN 1 ELSE 0 END) AS over_48h
 FROM tickets WHERE complaint_type = 'Missed Collection'
 GROUP BY borough
)
SELECT *, ROUND(100.0 * over_48h / NULLIF(measured,0),1) AS over_48h_pct,
       RANK() OVER (ORDER BY requests DESC) AS volume_rank,
       RANK() OVER (ORDER BY over_48h DESC) AS wait_rank
FROM counts ORDER BY wait_rank, borough;
