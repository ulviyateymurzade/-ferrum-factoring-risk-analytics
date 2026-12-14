"""Xam CSV -> təmizləmə -> SQLite bazası."""
import sqlite3
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def main():
    inv = pd.read_csv(DATA / "invoices_raw.csv")
    clients = pd.read_csv(DATA / "clients_raw.csv")
    debtors = pd.read_csv(DATA / "debtors.csv")
    log = {"xam sətir": len(inv)}

    inv = inv.drop_duplicates(subset="invoice_id")
    log["dublikat silindi"] = log["xam sətir"] - len(inv)

    missing = inv["amount"].isna()
    log["məbləği boş (ayrıca saxlanıldı)"] = int(missing.sum())
    inv[missing].to_csv(DATA / "rejected_invoices.csv", index=False)
    inv = inv[~missing].copy()

    # Fərziyyə: mənfi məbləğ daxiletmə səhvidir (real işdə mənbə sahibi ilə dəqiqləşdirilməlidir)
    log["mənfi məbləğ düzəldildi"] = int((inv["amount"] < 0).sum())
    inv["amount"] = inv["amount"].abs()
    clients["sector"] = clients["sector"].str.strip()

    inv.to_csv(DATA / "invoices_clean.csv", index=False)
    clients.to_csv(DATA / "clients_clean.csv", index=False)

    with sqlite3.connect(ROOT / "factoring.db") as con:
        inv.to_sql("invoices", con, if_exists="replace", index=False)
        clients.to_sql("clients", con, if_exists="replace", index=False)
        debtors.to_sql("debtors", con, if_exists="replace", index=False)

    for k, v in log.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()
