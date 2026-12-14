-- name: kpi
-- Ümumi göstəricilər (hesabat tarixi: 2026-11-30)
SELECT COUNT(*) AS invoice_count,
       ROUND(SUM(amount), 0) AS total_amount,
       ROUND(SUM(amount * fee_rate), 0) AS fee_income,
       ROUND(SUM(CASE WHEN paid_date IS NULL THEN amount * advance_rate ELSE 0 END), 0) AS open_exposure,
       ROUND(100.0 * SUM(CASE WHEN paid_date IS NULL AND due_date < '2026-11-30' THEN amount ELSE 0 END)
             / NULLIF(SUM(CASE WHEN paid_date IS NULL THEN amount ELSE 0 END), 0), 1) AS overdue_pct
FROM invoices;

-- name: aging
-- Açıq fakturaların gecikmə qrupları
WITH open_inv AS (
    SELECT amount,
           CAST(julianday('2026-11-30') - julianday(due_date) AS INTEGER) AS dpd
    FROM invoices
    WHERE paid_date IS NULL
)
SELECT CASE WHEN dpd <= 0  THEN '0. Vaxtı çatmayıb'
            WHEN dpd <= 30 THEN '1. 1-30 gün'
            WHEN dpd <= 60 THEN '2. 31-60 gün'
            WHEN dpd <= 90 THEN '3. 61-90 gün'
            ELSE '4. 90+ gün' END AS bucket,
       COUNT(*) AS invoices,
       ROUND(SUM(amount), 0) AS amount
FROM open_inv
GROUP BY bucket
ORDER BY bucket;

-- name: sector_risk
-- Sektor üzrə gecikmə faizi (yalnız vaxtı çatmış fakturalar)
SELECT c.sector,
       COUNT(*) AS invoices,
       ROUND(100.0 * AVG(CASE WHEN COALESCE(i.paid_date, '2026-11-30') > i.due_date THEN 1 ELSE 0 END), 1) AS late_pct
FROM invoices i
JOIN clients c ON c.client_id = i.client_id
WHERE i.due_date < '2026-11-30'
GROUP BY c.sector
ORDER BY late_pct DESC;

-- name: concentration
-- Ən böyük 10 alıcının açıq portfeldə payı (konsentrasiya riski)
SELECT d.debtor_name,
       ROUND(SUM(i.amount), 0) AS open_amount,
       ROUND(100.0 * SUM(i.amount) / SUM(SUM(i.amount)) OVER (), 1) AS share_pct,
       RANK() OVER (ORDER BY SUM(i.amount) DESC) AS rnk
FROM invoices i
JOIN debtors d ON d.debtor_id = i.debtor_id
WHERE i.paid_date IS NULL
GROUP BY d.debtor_name
ORDER BY open_amount DESC
LIMIT 10;

-- name: monthly
-- Aylıq dövriyyə və əvvəlki aya görə dəyişim
WITH m AS (
    SELECT substr(issue_date, 1, 7) AS month, SUM(amount) AS volume
    FROM invoices GROUP BY 1
)
SELECT month,
       ROUND(volume, 0) AS volume,
       ROUND(100.0 * (volume - LAG(volume) OVER (ORDER BY month))
             / LAG(volume) OVER (ORDER BY month), 1) AS mom_pct
FROM m ORDER BY month;
