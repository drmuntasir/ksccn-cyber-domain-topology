#!/usr/bin/env python3
"""Rebuilds every dataset in data/ from the paper:
Mamun, S.M. (2026) The Topology of Emergent Cybersecurity Domains (expanded edition). KSCCN. doi:10.5281/zenodo.25102143
Values are transcribed from the paper's text, Tables 1-4 and its interactive graphics; the PLOB curve is computed from Equation (3).
No value is estimated or invented here."""
import csv, json, hashlib, math, re
from pathlib import Path
D = Path(__file__).resolve().parent
def w(name, header, rows, note):
    with open(D / name, 'w', newline='', encoding='utf-8') as f:
        c = csv.writer(f); c.writerow(header); c.writerows(rows)
    META[name] = note
META = {}
# Tables 1-4 from the paper's markdown
src = (D / 'paper_tables.md').read_text(encoding='utf-8')
blocks = [b for b in src.split('\n\n') if b.strip().startswith('|')]
names = ['table1_definitional_paradigms.csv','table2_emergent_subdomains.csv','table3_pnt_verification_regimes.csv','table4_crypto_zk_primitives.csv']
notes = ['Table 1: six definitional paradigms of the cyber domain','Table 2: emergent sub-domains, maturity as of Dec 2026','Table 3: PNT and verification regimes','Table 4: cryptographic and zero-knowledge primitives']
for b, n, t in zip(blocks, names, notes):
    rows = [[x.strip().replace('**','').replace('\\_','_') for x in re.split(r'(?<!\\)\|', r.strip().strip('|'))] for r in b.strip().split('\n')]
    rows = [r for r in rows if not all(re.fullmatch(r':?-{3,}:?', x) for x in r)]
    w(n, rows[0], rows[1:], t)
w('fig2_ip_geolocation_failure.csv', ['segment','metric','low','high','unit','source'],
  [['Africa (4 providers)','share of lookups >100 km off',66,72,'%','Nabi et al. 2026 (industry summary)'],
   ['Asia (4 providers)','share of lookups >100 km off',53,61,'%','Nabi et al. 2026 (industry summary)'],
   ['Europe (4 providers)','share of lookups >100 km off',9,20,'%','Nabi et al. 2026 (industry summary)'],
   ['Global mobile prefixes','share spanning >100 km',70,70,'%','Nabi et al. 2026 (summary)'],
   ['Mobile networks (CGNAT)','median error',179,207,'km','2026 industry review, GPS ground truth'],
   ['Fixed broadband','median error',3,16,'km','2026 industry review, GPS ground truth'],
   ['Global false declines','2026 estimate',231,231,'USD billion','vendor-compiled commerce analyses'],['Global false declines','2027 projection',265,265,'USD billion','vendor-compiled commerce analyses'],
   ['Direct e-commerce merchant fraud','2027 projection',43.6,43.6,'USD billion','Datos Insights']], 'Figure 2 (all three panels)')
w('fig3_pnt_holdover_points.csv', ['regime','holdover_hours','one_way_radius_m','basis'],
  [['Standalone CSAC, Allan-deviation bound',1,16.2,'sigma_y 1.5e-11'],['Standalone CSAC reaches 1 us',2,299.8,'1 us in 2-4 h (lower)'],['Standalone CSAC reaches 1 us',4,299.8,'1 us in 2-4 h (upper)'],
   ['GPSDO-disciplined CSAC (linearised 1 us/24 h)',1,12.5,'~41.7 ns/hr'],['GPSDO-disciplined CSAC (linearised 1 us/24 h)',24,299.8,'1 us/24 h'],
   ['5G alignment target (reference)', '', 30.0, '+/-100 ns'],['White Rabbit 950 km (reference)','',0.60,'+/-2 ns']], 'Figure 3 panel A')
w('fig3_gnss_spoofing.csv', ['indicator','period','value','unit','source'],
  [['Average spoofed flights per day','early 2024',300,'flights/day','OPSGROUP'],['Average spoofed flights per day','September 2024',1500,'flights/day','OPSGROUP'],
   ['Spoofing surge','2024',500,'%','OPSGROUP'],['Increase in spoofing incidents vs 2023','2025',193,'%','IATA'],
   ['Affected flights, Baltic-Eastern European corridor','Jan-Apr 2025',123000,'flights','aviation trade report citing a regulatory filing'],
   ['Airlines affected','Jan-Apr 2025',365,'airlines','same'],['Regional flights disrupted','April 2025',27.4,'%','same']], 'Figure 3 panel B')
w('fig4_lightcone_radius.csv', ['regime','delta_t','one_way_radius_m','two_way_radius_m'],
  [['White Rabbit fiber (16 km)','0.52 ns',0.155,0.077],['White Rabbit fiber (950 km)','2.0 ns',0.600,0.300],['CSAC-SA65 holdover (1 h)','54 ns',16.189,8.094],
   ['5G GNSS sync target','100 ns',29.979,14.990],['CSAC-SA65 holdover (24 h)','1.0 us',299.792,149.896],['Standard WAN NTP','10 ms',2997925,1498962]], 'Figure 4 panel A; radius = c * delta_t')
rows=[]
for L in range(1, 201):
    r=[L]
    for a in (0.20, 0.16):
        eta = 10 ** (-a * L / 10); r.append(round(-math.log2(1 - eta), 6))
    rows.append(r)
w('fig4_plob_capacity_curve.csv', ['fiber_km','C_PLOB_bits_per_mode_0.20dB_km','C_PLOB_bits_per_mode_0.16dB_km'], rows, 'Figure 4 panel B; computed from Equation (3)')
w('fig5_sheaf_diagnostics.csv', ['scenario','stalk_dim_d','lambda_gap_or_lambda2','dim_H0','note'],
  [['Full three-stratum cover (GNSS+WR+QPV)',4,5.6411,4,'healthy'],['GNSS jammed (WR+QPV)',4,2.6411,4,'resilient'],['GNSS+QPV denied (WR fiber only)',4,2.0,4,'resilient'],
   ['Partitioned (fiber cuts isolate 2 nodes)',4,4.0,8,'gap of sub-component only'],['GNSS spoofed, 1.0 rad on one link',4,0.1356,2,'97.6% drop'],['GNSS spoofed, 0.2 rad on one link',4,0.0059,2,'99.9% drop'],
   ['Full three-stratum cover',1,5.6411,1,'scalar lambda_2'],['GNSS jammed',1,2.6411,1,'scalar lambda_2'],['GNSS+QPV denied',1,2.0,1,'scalar lambda_2'],['Plus one fiber cut',1,1.3142,1,'scalar lambda_2'],['Disconnected',1,0.0,3,'scalar lambda_2']], 'Figure 5; worked model of Section 6.2')
w('fig6_state_continuity_latency.csv', ['mechanism','operation','low_ms','high_ms','other'],
  [['Intel SGX NV monotonic counter','increment',80,250,'wear-out after 1.05 million writes'],['Intel SGX NV monotonic counter','read',60,140,''],
   ['ROTE','LAN update',1,2,'n >= f + 2u + 1 assisting TEEs'],['Narrator','update (5-node LAN)',3,8,'6,000 updates/s; 30x ROTE, 70x TPM throughput']], 'Figure 6 panel C')
w('fig8_artifact_sizes.csv', ['artifact','bytes','group'],
  [['Ed25519 signature',64,'classical'],['Groth16 zk-SNARK proof',192,'classical'],['PLONK zk-SNARK proof',576,'classical'],['ML-KEM-768 ciphertext (FIPS 203)',1088,'PQC'],
   ['ML-KEM-1024 ciphertext (CNSA 2.0)',1568,'PQC'],['ML-DSA-65 signature (FIPS 204)',3309,'PQC'],['ML-DSA-87 signature (CNSA 2.0)',4627,'PQC'],
   ['SLH-DSA-128s signature (FIPS 205)',7856,'PQC'],['Raw zk-STARK proof (benchmark)',42000,'PQ transparent'],['SLH-DSA-256f signature (FIPS 205)',49856,'PQC']], 'Figure 8 panel A; Table 4')
w('fig8_corridor_npv.csv', ['scenario','npv_5yr_usd_million','payback_years','capex_usd_million'],
  [['B1 dark-fiber IRU (high volume)',4.30,0.66,0.85],['B2 greenfield fiber 20k/km (high)',3.60,1.20,1.55],['B1 IRU + metro QPV core (high)',3.46,1.18,1.45],
   ['B1 dark-fiber IRU (base case)',2.30,1.08,0.85],['B2 greenfield fiber 20k/km (base)',1.60,1.96,1.55],['B1 IRU + metro QPV core (base)',1.46,1.99,1.45],['B1 dark-fiber IRU (conservative)',0.91,1.93,0.85]],
  'Figure 8 panel B; illustrative parametric model, 8% discount rate, 10-node 50 km corridor (modelled, not observed)')
w('fig9_legal_milestones.csv', ['date','jurisdiction','milestone','date_precision'],
  [['2014-04-08','EU','Digital Rights Ireland (CJEU)','paper gives year; day from public record'],['2017-08-24','India','Justice K.S. Puttaswamy (Retd.) v. Union of India','paper'],
   ['2018-06-22','US','Carpenter v. United States','paper gives year; day from public record'],['2020-01-10','India','Anuradha Bhasin','paper gives year; day from public record'],
   ['2020-10-06','EU','La Quadrature du Net (CJEU)','paper gives year; day from public record'],['2022-09-20','EU','SpaceNet AG and Telekom Deutschland (C-793/19 & C-794/19)','paper'],
   ['2023-06-08','Africa','Malabo Convention enters into force','paper'],['2023-08-11','India','Digital Personal Data Protection Act 2023','paper gives year; day from public record'],
   ['2024-08-09','US','United States v. Smith (5th Cir.)','paper'],['2025-11-06','South Asia','Personal Data Protection Ordinance 2025 effective','paper'],['2026-06-29','US','Chatrie v. United States','paper']], 'Figure 9 panel A')
w('bgp_routing_security.csv', ['metric','value','unit','date','source'],
  [['RPKI ROA coverage, all prefixes',70.14,'%','2026-12-07','Hurricane Electric'],['Routed prefixes',1685235,'prefixes','2026-12-07','Hurricane Electric'],
   ['ROA coverage IPv4',69.34,'%','2026-12-07','Hurricane Electric'],['ROA coverage IPv6',73.12,'%','2026-12-07','Hurricane Electric'],
   ['Global ROV adoption',26.92,'%','late July 2026','APNIC Labs'],['ROV ARIN',61.3,'%','2026','APNIC Labs'],['ROV APNIC',13.2,'%','2026','APNIC Labs'],
   ['ROV South Asia',3.14,'%','2026','APNIC Labs'],['ROV India',0.99,'%','2026','APNIC Labs'],['ASPA coverage of routed ASNs',4.60,'%','2026-12-07','4,135 of 89,880 ASNs']], 'Section 3.1 and Table 2')
w('fig1_strata_indicators.csv', ['stratum','name','indicator'],
  [[1,'Subsea, terrestrial and multi-orbit physical substrate','>99% of intercontinental traffic on ~500-600 subsea systems (>1.5M km)'],[1,'','44 reported cable damages 2024-2025 (25% anchor dragging)'],[1,'','~62 vessels (<20 repair-dedicated); ~40-day median repair'],[1,'','IRIS2: 348 satellites (330 LEO + 18 MEO), FOC 2032'],
   [2,'Multi-stratum PNT and quantum timing fabric','~1,500 spoofed flights/day (Sep 2024)'],[2,'','~123,000 flights across 365 airlines affected, Jan-Apr 2025'],[2,'','10 ms NTP jitter ~ 3,000 km causal horizon; WR 0.52 ns ~ 0.155 m'],
   [3,'Silicon root of trust and hardware enclaves','SGX NV counters 80-250 ms per increment; wear-out at 1.05M writes'],[3,'','ROTE 1-2 ms; Narrator 3-8 ms at 6,000 updates/s'],
   [4,'Logical routing and post-perimeter Zero Trust planes','RPKI ROA 70.14%; ROV 26.92%; ASPA 4.60%'],[4,'','IP geolocation fails >50% at 100 km across Asia and Africa'],
   [5,'Autonomous agentic meshes and delegation graphs','OWASP Agentic Top 10 ASI01-ASI10'],[5,'','CVE-2025-6514 CVSS 9.6, >437,000 downloads'],
   [6,'Sovereign legal and constitutional governance envelope','28 competing definitions of cyberspace'],[6,'','Chatrie (29 Jun 2026); SpaceNet (20 Sep 2022); Malabo in force 8 Jun 2023']], 'Figure 1')
man = {'paper_doi':'10.5281/zenodo.25102143','files':{}}
for n in sorted(META):
    b=(D/n).read_bytes(); man['files'][n]={'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'rows':b.decode('utf-8').count('\n')-1,'description':META[n]}
json.dump(man, open(D/'manifest.json','w'), indent=1, ensure_ascii=False)
print(len(META),'datasets')
