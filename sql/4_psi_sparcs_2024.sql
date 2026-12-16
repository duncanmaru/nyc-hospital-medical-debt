-- PSI inputs (metric 1). Run in GrayTrail, database "health". Check column names with describe_relation first.
-- Discharges in the five boroughs, by operating certificate and primary payer, 2024.
SELECT operating_cert_number,
       count(*) AS discharges,
       count(*) FILTER (WHERE payment_typology_1 = 'Medicaid')  AS medicaid,
       count(*) FILTER (WHERE payment_typology_1 = 'Self-Pay')  AS self_pay
FROM ny_sparcs_raw_discharges
WHERE discharge_year = 2024
  AND hospital_county IN ('Bronx','Kings','Manhattan','New York','Queens','Richmond')
GROUP BY operating_cert_number;
-- Beds: NY ICR 2024, class 80 line 8 (total beds) and measure_name 'total_beds_certified'.
-- PSI = (hospital medicaid+self_pay / NYC total) / (hospital beds / NYC total beds), general acute hospitals only.
