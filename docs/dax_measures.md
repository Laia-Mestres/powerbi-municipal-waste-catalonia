# DAX Measures
 
All measures are defined on the `A02` table, which contains one row per municipality, year and waste fraction (473,404 rows).
 
Measure names are kept in Catalan, as in the original report.
 
| Measure | English meaning |
|---|---|
| `Tones totals` | Total waste (tonnes) |
| `Tones selectiva` | Separately collected waste (tonnes) |
| `% Recollida selectiva` | Separate collection rate |
 
## 1. Total waste
 
```dax
Tones totals = SUM ( A02[Tones] )
```
 
Sums all tonnes across the 20 waste fractions. The dataset's pre-calculated total columns were removed in Power Query, so nothing is counted twice. Format: thousands separator, 0 decimals.
 
## 2. Separately collected waste
 
```dax
Tones selectiva =
CALCULATE (
    [Tones totals],
    A02[Tipus de recollida] = "Selectiva"
)
```
 
Reuses `Tones totals` and keeps only the fractions classified as separate collection. Format: thousands separator, 0 decimals.
 
## 3. Separate collection rate
 
```dax
% Recollida selectiva =
DIVIDE ( [Tones selectiva], [Tones totals] )
```
 
`DIVIDE` is used instead of `/` so that divisions by zero return blank instead of an error. Format: percentage, 1 decimal.
 
## Validation
 
The measures were cross-checked with Python on the raw CSV ([`validation/validate_measures.py`](../validation/validate_measures.py)). The results matched the Power BI report exactly:
 
| Year | Separate (t) | Total (t) | Rate |
|---|---:|---:|---:|
| 2000 | 485,071 | 3,475,226 | 14.0% |
| 2005 | 1,222,172 | 4,197,917 | 29.1% |
| 2007 | 1,444,921 | 4,300,510 | 33.6% |
| 2010 | 1,698,667 | 4,189,956 | 40.5% |
| 2013 | 1,361,818 | 3,588,640 | 37.9% |
| 2015 | 1,444,593 | 3,706,246 | 39.0% |
| 2019 | 1,816,925 | 4,046,616 | 44.9% |
| 2020 | 1,822,023 | 3,970,621 | 45.9% |
| 2023 | 1,903,831 | 3,914,373 | 48.6% |
| 2024 | 1,965,330 | 3,995,725 | 49.2% |
| **2000–2024** | **35,749,160** | **98,489,349** | **36.3%** |
 
The script prints all 25 years; the table above shows a selection.
 