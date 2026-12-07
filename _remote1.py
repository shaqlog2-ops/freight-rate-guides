# -*- coding: utf-8 -*-
import sqlite3
db = sqlite3.connect("/opt/shaq-search/data/search.db")
cur = db.cursor()
print("=== VINTAGE SCAN ===")
for r in cur.execute("""
SELECT source_file, MIN(created_at), MAX(created_at), COUNT(*), MIN(expiry_date), MAX(expiry_date)
FROM carrier_rates
WHERE (source_file LIKE '%WCSA%' OR source_file LIKE '%ECSA%' OR source_file LIKE '%CBP%' OR source_file LIKE '%CARIB%')
  AND created_at >= date('now','-60 days')
GROUP BY source_file ORDER BY MAX(created_at) DESC LIMIT 15"""):
    print(r)
print()
print("=== LATEST dest summary (valid >= today) ===")
for r in cur.execute("""
SELECT source_file, destination_port, container_type, rate, currency, expiry_date, COUNT(*)
FROM carrier_rates
WHERE carrier='COSCO' AND expiry_date >= date('now')
  AND (source_file LIKE '%WCSA%' OR source_file LIKE '%ECSA%' OR source_file LIKE '%CBP%')
GROUP BY source_file, destination_port, container_type
ORDER BY source_file DESC, destination_port LIMIT 200"""):
    print(r)
