"""Lown Institute, "Are NYC hospitals earning their tax breaks?" (Nov 2022), fair share spending by hospital, 2019 data.
Source: https://lowninstitute.org/projects/are-nyc-hospitals-earning-their-tax-breaks/
Fair share = community investment - value of tax exemption (USD millions). Negative = deficit.
Group follows the DOHMH safety-net hospital list; opcert is the matching NY ICR filer where there is one."""
# name, group, opcert or None, mixed_campus, tax_exemption_m, community_investment_m, fair_share_m
LOWN = [
 ("NewYork-Presbyterian","other","7002054",True,492.7,133.7,-359.0),
 ("NYU Langone","other","7002053",True,261.6,95.1,-166.5),
 ("Mount Sinai Hospital","other","7002024",True,227.0,128.8,-98.2),
 ("NYP Brooklyn Methodist","other",None,False,70.8,27.6,-43.2),
 ("Staten Island University (Northwell)","other","7004003",False,52.2,26.7,-25.5),
 ("Mount Sinai St. Luke's and Roosevelt","other","7002032",True,65.0,39.8,-25.2),
 ("Wyckoff Heights","sn","7001035",False,12.9,8.6,-4.3),
 ("NewYork-Presbyterian Queens","sn","7003010",False,14.0,10.3,-3.7),
 ("Brooklyn Hospital Center","sn","7001003",False,19.7,18.1,-1.6),
 ("Lenox Hill (Northwell)","other","7002017",False,56.8,57.1,0.254),
 ("BronxCare","sn","7000001",False,26.3,28.0,1.7),
 ("New York Community Hospital of Brooklyn","other",None,False,0.282,4.5,4.2),
 ("Richmond University","sn","7004010",False,9.5,17.7,8.2),
 ("Flushing","sn","7003001",False,9.9,26.1,16.2),
 ("Maimonides","sn","7001020",False,51.2,71.3,20.1),
 ("St. John's Episcopal","sn","7001024",False,4.4,28.2,23.9),
 ("St. Barnabas (SBH Health System)","sn","7000014",False,6.9,35.2,28.3),
 ("Jamaica","sn","7003003",False,8.1,38.1,30.0),
 ("Brookdale (One Brooklyn Health)","sn","7001002",False,7.2,37.3,30.1),
 ("Mount Sinai Beth Israel","sn","7002002",False,32.0,85.0,52.9),
 ("Montefiore","sn","7000006",False,109.1,185.1,76.0),
]
# 2024 ICR, Exhibit 49 class 4804 (all patients): line 123 cost of charity care, line 129 cost of non-Medicare bad debt.
BD = {"7000001":(13434453,72848412),"7000002":(111393778,37439872),"7000006":(44663244,6258435),"7000008":(103494486,27318020),
"7000011":(None,-351085),"7000014":(23277057,22596309),"7001002":(28537299,4945839),"7001003":(4247974,1675695),"7001008":(44726,3862938),
"7001009":(88345015,16234136),"7001016":(110374792,50530640),"7001020":(24469372,1903800),"7001024":(2616666,3269511),"7001035":(4272006,305057),
"7001037":(1974288,7554586),"7001045":(75828041,21935682),"7002001":(213592504,66050547),"7002002":(14290732,1240024),"7002009":(56648452,28825191),
"7002012":(9582512,2543256),"7002017":(22164775,859694),"7002020":(20766256,10952930),"7002021":(101157443,14624703),"7002024":(56796059,2477708),
"7002026":(3327159,142474),"7002032":(46846227,2705940),"7002043":(1247905,598244),"7002053":(110636553,3129703),"7002054":(111437613,15433515),
"7003000":(187742205,62445884),"7003001":(10002012,8013607),"7003003":(20816742,19852167),"7003004":(40946704,782774),"7003007":(141981851,26069001),
"7003010":(21402921,2251333),"7004003":(13523200,350575),"7004010":(9046623,3368366)}
