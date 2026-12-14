"""SQL sorğularını işlədir, nəticələri çap edir və qrafiklər yaradır."""
import sqlite3
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def load_queries():
    text = (ROOT / "sql" / "analysis.sql").read_text(encoding="utf-8")
    return {b.split("\n", 1)[0].strip(): b.split("\n", 1)[1]
            for b in text.split("-- name:")[1:]}


def chart(df, x, y, title, file, kind="bar"):
    ax = df.plot(x=x, y=y, kind=kind, legend=False, figsize=(9, 4.5), color="#1f4e79")
    ax.set_title(title)
    ax.set_xlabel("")
    plt.tight_layout()
    plt.savefig(ROOT / "images" / file, dpi=120)
    plt.close()


def main():
    (ROOT / "images").mkdir(exist_ok=True)
    with sqlite3.connect(ROOT / "factoring.db") as con:
        res = {n: pd.read_sql(q, con) for n, q in load_queries().items()}
    for name, df in res.items():
        print(f"\n=== {name} ===\n{df.to_string(index=False)}")
    chart(res["aging"], "bucket", "amount", "Açıq portfel: gecikmə qrupları (AZN)", "aging.png")
    chart(res["sector_risk"], "sector", "late_pct", "Sektor üzrə gecikən fakturalar (%)", "sector_risk.png")
    chart(res["monthly"], "month", "volume", "Aylıq faktorinq dövriyyəsi (AZN)", "monthly.png", "line")


if __name__ == "__main__":
    main()
