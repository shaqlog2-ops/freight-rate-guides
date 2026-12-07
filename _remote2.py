# -*- coding: utf-8 -*-
import sqlite3
db = sqlite3.connect("/opt/shaq-search/data/search.db")
cur = db.cursor()
print("=== WCSA Tier main-port flat rates by vintage (trend) ===")
for r in cur.execute("""
SELECT source_file, MIN(rate), MAX(rate), COUNT(DISTINCT destination_port)
FROM carrier_rates
WHERE carrier='COSCO'
  AND (source_file LIKE '%WCSA_GUIDELINE_TIER%')
  AND UPPER(destination_port) IN ('MANZANILLO','CALLAO','SAN ANTONIO','VALPARAISO','BUENAVENTURA','GUAYAQUIL')
  AND container_type IN ('20GP','40GP')
  AND UPPER(origin_port) IN ('SHANGHAI','NINGBO','QINGDAO','XIAMEN','YANTIAN','SHEKOU','DALIAN','XINGANG','TIANJIN','SHENZHEN','FUZHOU')
GROUP BY source_file ORDER BY source_file"""):
    print(r)
print()
print("=== 12.05-12.14: origin tiers to MANZANILLO (all origins) ===")
for r in cur.execute("""
SELECT origin_port, container_type, rate
FROM carrier_rates
WHERE carrier='COSCO' AND source_file LIKE '%WCSA_GUIDELINE_TIER_12.05-12.14%'
  AND UPPER(destination_port)='MANZANILLO'
ORDER BY container_type, rate, origin_port"""):
    print(r)
print()
print("=== 12.05-12.14: full dest list with rates (20GP/40GP/40HQ, flat origins) ===")
for r in cur.execute("""
SELECT destination_port, container_type, MIN(rate), MAX(rate), COUNT(*)
FROM carrier_rates
WHERE carrier='COSCO' AND source_file LIKE '%WCSA_GUIDELINE_TIER_12.05-12.14%'
GROUP BY destination_port, container_type
ORDER BY MIN(rate), destination_port, container_type"""):
    print(r)
print()
print("=== 11.23-11.30 & 12.01-12.07 tiers: flat main-origin rates per dest (for WoW) ===")
for r in cur.execute("""
SELECT source_file, destination_port, container_type, MIN(rate)
FROM carrier_rates
WHERE carrier='COSCO'
  AND (source_file LIKE '%WCSA_GUIDELINE_TIER%11.23-11.30%' OR source_file LIKE '%WCSA_GUIDELINE_TIER_12.01-12.07%')
  AND UPPER(destination_port) IN ('MANZANILLO','CALLAO','CHANCAY','SAN ANTONIO','VALPARAISO','BUENAVENTURA','GUAYAQUIL','POSORJA','ENSENADA','LAZARO CARDENAS','LIRQUEN','IQUIQUE','ARICA','ACAJUTLA','PAITA','MATARANI','PUERTO CALDERA','PUERTO QUETZAL','CORINTO','SAN LORENZO')
GROUP BY source_file, destination_port, container_type
ORDER BY source_file, MIN(rate), destination_port"""):
    print(r)
