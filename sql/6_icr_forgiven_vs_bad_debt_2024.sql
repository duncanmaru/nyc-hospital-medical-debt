-- Question 3: unpaid bills forgiven vs written off, 2024 ICR as filed (unaudited), NYC filers.
-- Ex49 class 4804 (all patients): line 123 = cost of charity care; line 129 = cost of non-Medicare bad debt.
-- forgiven_pct = L123 / (L123 + L129). Left out: no L123, negative L129, or total under $1M.
WITH r AS (SELECT DISTINCT opcert FROM ny_icr_filer_roster WHERE nyc_scope='nyc' AND year=2024 AND data_basis='reported')
SELECT m.operating_certificate_number AS opcert,
  MAX(value) FILTER (WHERE class_code=4804 AND line=123) AS charity_care_cost,
  MAX(value) FILTER (WHERE class_code=4804 AND line=129) AS bad_debt_cost_non_medicare
FROM v_ny_icr_measures m JOIN r ON r.opcert=m.operating_certificate_number
WHERE m.year=2024 AND m.data_basis='reported' AND m.class_code=4804 AND m.line IN (123,129)
GROUP BY 1 ORDER BY 1;
