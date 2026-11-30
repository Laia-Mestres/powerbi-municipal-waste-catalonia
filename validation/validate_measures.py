"""
Cross-checks the Power BI DAX measures against the raw CSV.

Usage:
    python validate_measures.py path/to/Estadistiques_de_residus_municipals.csv

The CSV uses Spanish/Catalan number formatting ("1.234,56"), so values are
parsed manually. Only the 20 raw waste fractions are summed; pre-calculated
columns (totals, percentages, kg per inhabitant) are ignored, exactly as in
the Power BI model.
"""

import sys

import pandas as pd

SEPARATE = [
    "Autocompostatge", "Matèria orgànica", "Poda i jardineria",
    "Paper i cartró", "Vidre", "Envasos lleugers",
    "Residus voluminosos + fusta", "RAEE", "Ferralla", "Olis vegetals",
    "Tèxtil", "Runes", "Residus en Petites Quantitats (RPQ)", "Piles",
    "Medicaments", "Altres recollides selectives",
]
MIXED = [
    "Resta a Dipòsit", "Resta a Incineració",
    "Resta a Tractament Mecànic Biològic", "Resta (sense desglossar)",
]


def to_number(value: str):
    value = value.strip()
    if value in ("", "NA"):
        return None
    return float(value.replace(".", "").replace(",", "."))


def main(path: str) -> None:
    df = pd.read_csv(path, dtype=str, keep_default_na=False)
    for col in SEPARATE + MIXED:
        df[col] = df[col].map(to_number)
    df["Any"] = df["Any"].astype(int)

    df["separate"] = df[SEPARATE].sum(axis=1)
    df["total"] = df["separate"] + df[MIXED].sum(axis=1)

    by_year = df.groupby("Any")[["separate", "total"]].sum()
    by_year["rate_%"] = by_year["separate"] / by_year["total"] * 100

    print(f"Rows: {len(df):,} | Empty fraction cells: "
          f"{int(df[SEPARATE + MIXED].isna().sum().sum())}")
    print(by_year.round({"separate": 0, "total": 0, "rate_%": 1}).to_string())

    s, t = df["separate"].sum(), df["total"].sum()
    print(f"\n2000-2024: separate {s:,.0f} t | total {t:,.0f} t | rate {s / t:.1%}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python validate_measures.py <csv_path>")
    main(sys.argv[1])
