SELECT COALESCE(SUM(CASE kind
  WHEN 'sale' THEN amount_yen
  WHEN 'refund' THEN -amount_yen
  ELSE 0
END), 0) AS net_sales
FROM register_log
WHERE day = :day;
