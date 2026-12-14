# Power BI dashboard (addım-addım)

1. `python run.py` işlədin.
2. Power BI Desktop → Get data → Text/CSV: `data/invoices_clean.csv`, `data/clients_clean.csv`, `data/debtors.csv`.
3. Power Query-də tarix sütunlarının tipi Date, məbləğlər Decimal olsun.
4. Modeling → New table (`measures.dax` faylındakı `Calendar`), sonra Mark as date table.
5. Model (star schema), hamısı 1→*, tək istiqamətli:
   - clients[client_id] → invoices[client_id]
   - debtors[debtor_id] → invoices[debtor_id]
   - Calendar[Date] → invoices[issue_date]
6. `measures.dax` faylındakı ölçüləri bir-bir əlavə edin.
7. Səhifələr:
   - **İcmal:** 4 KPI kartı, aylıq dövriyyə xətti, sektor slicer-i.
   - **Risk:** Aging sütun qrafiki, sektor üzrə gecikmə %, Top 10 alıcı cədvəli.
8. Dashboard-un ekran şəklini `images/dashboard.png` kimi əlavə edin.
