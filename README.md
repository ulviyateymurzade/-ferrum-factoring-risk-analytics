# Faktorinq portfelinin risk analizi

**Məqsəd:** faktorinq şirkəti üçün gecikmə, sektor riski, alıcı konsentrasiyası və dövriyyə dinamikasını izləmək.

> Bütün məlumatlar sintetikdir (uydurma). Layihə heç bir real şirkətin məlumatını əks etdirmir.

## Alətlər
Python (pandas, matplotlib), SQL (SQLite: JOIN, CTE, window functions), Power BI / DAX

## İşə salmaq
```
pip install -r requirements.txt
python run.py
```

## Axın
Generasiya → təmizləmə (dublikat, boş və mənfi məbləğ) → SQLite → SQL analizi → qrafiklər → Power BI

## Əsas nəticələr (hesabat tarixi 30.11.2026)
- Vaxtı keçmiş açıq məbləğin payı: 15.3%
- Tikintidə gecikən fakturalar 45.3%, digər sektorlarda 20-24%
- Ən böyük alıcının açıq portfeldə payı 5.1%
- Qeyd: 2026-11 natamam aydır (məlumat 21 noyabrda bitir)

![Aging](images/aging.png)
![Sektor riski](images/sector_risk.png)
![Aylıq dövriyyə](images/monthly.png)
