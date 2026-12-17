-- GrayTrail "health" database. NY Institutional Cost Report (ICR), NYC filers.
-- 2024 and 2022 = audited (2024 audited files loaded 2026-12-17). Never mix data_basis.
-- Ex49 line 123 cost of charity care: class 4805 = uninsured (col 1), 4806 = insured cost-sharing (col 2), 4804 = total.
-- Ex26 total operating expenses: class 308 line 25 (equals class 285 line 6 for all 40 NYC filers, 2024).
-- Ex32 discharges: class 270 line 211 = total discharges, line 270 = Medicaid subtotal (broader than MCO 200 + FFS 214), 212 = Medicaid %.
-- Ex50 financial aid funnel: v_ny_icr_financial_aid_funnel_by_hospital (NULL = not filed, not zero).
WITH r AS (
  SELECT DISTINCT opcert, year, data_basis, canonical_name, facility_id
  FROM ny_icr_filer_roster
  WHERE nyc_scope = 'nyc'
    AND ((year = 2024 AND data_basis = 'audited') OR (year = 2022 AND data_basis = 'audited'))
),
m AS (
  SELECT operating_certificate_number AS opcert, year, data_basis,
    MAX(value) FILTER (WHERE class_code = 4805 AND line = 123) AS cc_uninsured,
    MAX(value) FILTER (WHERE class_code = 4806 AND line = 123) AS cc_insured,
    MAX(value) FILTER (WHERE class_code = 4804 AND line = 123) AS cc_total,
    MAX(value) FILTER (WHERE class_code = 308  AND line = 25)  AS total_opex,
    MAX(value) FILTER (WHERE class_code = 270  AND line = 270) AS medicaid_discharges,
    MAX(value) FILTER (WHERE class_code = 270  AND line = 211) AS total_discharges
  FROM v_ny_icr_measures
  WHERE year IN (2022, 2024)
  GROUP BY 1, 2, 3
)
SELECT r.opcert, r.year, r.data_basis, r.canonical_name,
       m.cc_uninsured, m.cc_insured, m.cc_total, m.total_opex,
       m.medicaid_discharges, m.total_discharges,
       f.applied, f.approved, f.denied, f.pending, f.incomplete
FROM r
LEFT JOIN m USING (opcert, year, data_basis)
LEFT JOIN v_ny_icr_financial_aid_funnel_by_hospital f
  ON f.operating_certificate_number = r.opcert AND f.year = r.year AND f.data_basis = r.data_basis
ORDER BY r.year DESC, r.canonical_name;
-- Column names in the funnel view were read with describe_relation; adjust if the view changes.
