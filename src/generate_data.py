"""Sintetik (uydurma) faktorinq məlumatı yaradır. Real müştəri məlumatı deyil."""
from pathlib import Path
import numpy as np
import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data"
AS_OF = pd.Timestamp("2026-11-30")   # hesabat tarixi


def main():
    DATA.mkdir(exist_ok=True)
    rng = np.random.default_rng(42)   # eyni nəticə üçün sabit seed
    sectors = ["Topdan satış", "Tikinti", "İstehsal", "Təchizat"]

    clients = pd.DataFrame({
        "client_id": range(1, 61),
        "client_name": [f"Şirkət {i:02d}" for i in range(1, 61)],
        "sector": rng.choice(sectors, 60, p=[0.4, 0.15, 0.22, 0.23]),
    })
    debtors = pd.DataFrame({
        "debtor_id": range(1, 41),
        "debtor_name": [f"Alıcı {i:02d}" for i in range(1, 41)],
    })

    n = 2500
    client_id = rng.integers(1, 61, n)
    issue = pd.Timestamp("2025-01-01") + pd.to_timedelta(rng.integers(0, 690, n), unit="D")
    term = rng.choice([30, 60, 90], n, p=[0.35, 0.45, 0.2])
    due = issue + pd.to_timedelta(term, unit="D")
    amount = np.round(rng.lognormal(9.2, 0.7, n), 2)

    sector = clients.set_index("client_id").loc[client_id, "sector"].to_numpy()
    late_prob = np.where(sector == "Tikinti", 0.45, 0.22)   # tikinti daha riskli
    late = rng.random(n) < late_prob
    delay = np.where(late, rng.gamma(2.0, 18, n).astype(int) + 1, -rng.integers(0, 8, n))
    paid = pd.Series(due + pd.to_timedelta(delay, unit="D"))
    paid[paid > AS_OF] = pd.NaT   # hələ ödənilməyib

    inv = pd.DataFrame({
        "invoice_id": range(1, n + 1),
        "client_id": client_id,
        "debtor_id": rng.integers(1, 41, n),
        "issue_date": issue,
        "due_date": due,
        "paid_date": paid,
        "amount": amount,
        "advance_rate": rng.choice([0.8, 0.85, 0.9], n),
        "fee_rate": rng.choice([0.015, 0.02, 0.025], n),
    })

    # Qəsdən "çirkli" məlumat: təmizləmə bacarığını göstərmək üçün
    inv.loc[rng.choice(n, 30, replace=False), "amount"] *= -1
    inv.loc[rng.choice(n, 25, replace=False), "amount"] = np.nan
    inv = pd.concat([inv, inv.sample(40, random_state=1)], ignore_index=True)
    dirty = rng.choice(60, 12, replace=False)
    clients.loc[dirty, "sector"] = "  " + clients.loc[dirty, "sector"] + " "

    clients.to_csv(DATA / "clients_raw.csv", index=False)
    debtors.to_csv(DATA / "debtors.csv", index=False)
    inv.to_csv(DATA / "invoices_raw.csv", index=False)


if __name__ == "__main__":
    main()
