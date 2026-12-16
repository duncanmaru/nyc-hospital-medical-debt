"""Lown Institute, "Fair Share Spending, 2026" (FYE 2023 data), NYC hospitals, read from the public table at
https://lownhospitalsindex.org/hospital-fair-share-spending-2026/ on Dec 16, 2026.
Fair share = community investment - value of tax exemption (USD millions). Negative = deficit.
Covers every NYC hospital on the dashboard list that Lown scores. Not listed in 2026: NYP Brooklyn Methodist,
Rockefeller University Hospital; H+H and SUNY Downstate are public and not scored.
Group follows the DOHMH safety-net hospital list; opcert is the matching NY ICR filer."""
# lown_name, group, opcert, tax_exemption_m, community_investment_m, fair_share_m
LOWN = [
 ("Tisch Hospital","other","7002053",521.869013,227.959327,-293.909686),
 ("New York-Presbyterian Hospital","other","7002054",655.827109,407.440252,-248.386857),
 ("Memorial Hospital for Cancer and Allied Diseases","other","7002020",124.943147,31.912360,-93.030787),
 ("Hospital For Special Surgery","other","7002012",60.478398,31.990241,-28.488157),
 ("The Brooklyn Hospital Center","sn","7001003",9.590287,4.538695,-5.051592),
 ("Calvary Hospital","other","7000011",5.340040,0.922041,-4.417999),
 ("The New York Gracie Square Hospital","other","7002043",3.408647,1.257850,-2.150797),
 ("Ny Eye And Ear Infirmary Of Mount Sinai","sn","7002026",3.509959,2.252793,-1.257166),
 ("The Mount Sinai Hospital","other","7002024",192.150813,191.919168,-0.231645),
 ("Wyckoff Heights Medical Center","sn","7001035",9.400737,12.459660,3.058922),
 ("Maimonides Midwood","sn","7001008",1.692218,13.796125,12.103906),
 ("Flushing Hospital Medical Center","sn","7003001",19.030003,33.028150,13.998146),
 ("Montefiore Hospital Moses Campus","sn","7000006",114.459726,131.199525,16.739798),
 ("Jamaica Hospital Medical Center","sn","7003003",33.879108,54.672097,20.792988),
 ("Mount Sinai Morningside-West","other","7002032",75.819630,97.580707,21.761076),
 ("Richmond University Medical Center","sn","7004010",12.206874,36.821487,24.614612),
 ("Staten Island University Hospital","other","7004003",37.432397,63.962590,26.530192),
 ("BronxCare Hospital Center","sn","7000001",23.567104,50.569959,27.002854),
 ("Lenox Hill Hospital","other","7002017",41.074146,70.150773,29.076626),
 ("Maimonides Medical Center","sn","7001020",60.833571,90.760779,29.927207),
 ("St. John's Episcopal Hospital","sn","7001024",7.771511,49.637408,41.865896),
 ("St. Barnabas Hospital","sn","7000014",10.122168,54.803738,44.681569),
 ("Long Island Jewish Medical Center","other","7003004",91.610886,141.591952,49.981065),
 ("Mount Sinai Beth Israel","sn","7002002",34.797919,123.426358,88.628438),
 ("New York-Presbyterian Queens","sn","7003010",18.842523,120.447947,101.605423),
 ("One Brooklyn Health","sn","7001002",21.991495,157.853069,135.861573),
]
for n,g,o,t,c,f in LOWN: assert abs(c-t-f)<0.0011, n
