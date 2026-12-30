SELECT status, COUNT(id) AS requests, COUNT(hours_to_close) AS measured,
       COUNT(*) - COUNT(hours_to_close) AS unmeasured
FROM tickets GROUP BY status ORDER BY requests DESC;
