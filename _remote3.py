# -*- coding: utf-8 -*-
import sqlite3
db = sqlite3.connect("/opt/shaq-search/data/search.db")
cur = db.cursor()
print("=== San Antonio 40GP 4180 origins (12.05-12.14) ===")
for r in cur.execute("""
SELECT origin_port, rate FROM carrier_rates
WHERE carrier='COSCO' AND source_file LIKE '%WCSA_GUIDELINE_TIER_12.05-12.14%'
AND UPPER(destination_port)='SAN ANTONIO' AND container_type='40GP' AND rate < 4380
ORDER BY rate"""):
    print(r)
print("=== lcl_rates schema + LATAM rows ===")
for r in cur.execute("PRAGMA table_info(lcl_rates)"): print(r)
for r in cur.execute("""
SELECT destination_port, COUNT(*) FROM lcl_rates
WHERE expiry_date >= date('now')
AND (destination_port LIKE '%MANZANILLO%' OR destination_port LIKE '%CALLAO%' OR destination_port LIKE '%BUENAVENTURA%'
  OR destination_port LIKE '%GUAYAQUIL%' OR destination_port LIKE '%VALPARAISO%' OR destination_port LIKE '%SAN ANTONIO%'
  OR destination_port LIKE '%CHANCAY%' OR destination_port LIKE '%POSORJA%' OR destination_port LIKE '%CARTAGENA%')
GROUP BY destination_port LIMIT 20"""):
    print(r)
