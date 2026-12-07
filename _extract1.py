# -*- coding: utf-8 -*-
import paramiko, time, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

key = paramiko.RSAKey.from_private_key_file(r"C:\Users\DELL\WorkBuddy\2026-07-08-17-50-21\.ssh\shaq_lighthouse_key")
c = paramiko.SSHClient()
c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect("43.129.193.124", username="ubuntu", pkey=key, timeout=30)

script = r'''
import sqlite3, json
db = sqlite3.connect("/opt/shaq-search/data/search.db")
cur = db.cursor()

# 1. Freshest vintages per source_file (created_at recency), LATAM-relevant
print("=== VINTAGE SCAN (files containing WCSA / ECSA / CBP, last 60 days) ===")
for r in cur.execute("""
SELECT source_file, MIN(created_at), MAX(created_at), COUNT(*), MIN(expiry_date), MAX(expiry_date)
FROM carrier_rates
WHERE (source_file LIKE '%WCSA%' OR source_file LIKE '%ECSA%' OR source_file LIKE '%CBP%' OR source_file LIKE '%CARIB%')
  AND created_at >= date('now','-60 days')
GROUP BY source_file ORDER BY MAX(created_at) DESC LIMIT 15"""):
    print(r)

print()
print("=== LATEST WCSA-FILE dest summary (valid >= today) ===")
for r in cur.execute("""
SELECT source_file, destination_port, container_type, rate, currency, expiry_date, COUNT(*)
FROM carrier_rates
WHERE carrier='COSCO' AND expiry_date >= date('now')
  AND (source_file LIKE '%WCSA%' OR source_file LIKE '%ECSA%' OR source_file LIKE '%CBP%')
GROUP BY source_file, destination_port, container_type
ORDER BY source_file DESC, destination_port LIMIT 200"""):
    print(r)
'''
sftp = c.open_sftp()
sftp.put(r"C:\Users\DELL\WorkBuddy\2026-08-08-02-21-50\.workbuddy\gh-work\_extract1.py", "/tmp/_extract1.py")
time.sleep(1)
stdin, stdout, stderr = c.exec_command("python3 /tmp/_extract1.py", timeout=120)
out = stdout.read().decode('utf-8', 'replace')
err = stderr.read().decode('utf-8', 'replace')
print(out)
if err: print("ERR:", err[:2000])
c.close()
