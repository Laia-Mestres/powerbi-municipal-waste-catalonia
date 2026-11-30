# Power Query Steps
 
Data preparation was done in two stages: **A01** (cleaning the raw dataset) and **A02** (reshaping it for analysis). All steps are prefixed with `A01 ·` or `A02 ·` in Power Query for traceability.
 
## Source
 
- **Dataset:** Estadístiques de residus municipals (Transparència Catalunya, `69zu-w48s`)
- **Connection:** OData V4 – `https://analisi.transparenciacatalunya.cat/api/odata/v4/69zu-w48s`
- **Raw size:** 23,687 rows (municipality × year), 33 columns, years 2000–2024
## A01 – Data cleaning
 
| # | Step | Result |
|---|---|---|
| 1 | Set data types (year and population as whole numbers, tonnes as decimals) | Correct types for analysis |
| 2 | Trim and clean text columns | Removed extra spaces and hidden characters |
| 3 | Replace `"NA"` with `null` in the region column | Consistent missing values |
| 4 | Remove the technical `_id` column | Not needed for analysis |
| 5 | Remove duplicates by year + municipality code | 0 duplicates found (23,687 rows) |
| 6 | Restore the leading zero of the municipality code | Codes kept as text in their original 6-digit format |
| 7 | Rename columns | 33 columns with readable names |
 
**Decisions:**
- The 25 *"No territorialitzable"* rows (waste not assigned to any municipality, one per year) were kept, because they are part of the official totals.
- All 25 years were kept, with no row filters.
- Empty values in the waste fractions were kept and documented, not imputed. Most of them are in *Resta a dipòsit* (324 cells, concentrated in 2021). The rest belong to the 2020 *"No territorialitzable"* row, which has no breakdown for several fractions.
## A02 – Reshaping for analysis
 
| # | Step | Columns × rows |
|---|---|---|
| 1 | Remove the 8 pre-calculated columns (totals, percentages, kg per inhabitant) to avoid double counting | 33 → 25 col · 23,687 rows |
| 2 | **Unpivot** the 20 waste fractions, keeping year, municipality code, municipality, region and population | 25 → 7 col · 473,404 rows |
| 3 | Rename the unpivoted columns to `Fracció` (text) and `Tones` (decimal) | 7 col · 473,404 rows |
| 4 | Replace null regions with *"No territorialitzable"* | 7 col · 473,404 rows |
| 5 | Conditional column **`Grup`**: groups the 20 fractions into 6 categories | 8 col · 473,404 rows |
| 6 | Conditional column **`Tipus de recollida`**: *Resta* (mixed) or *Selectiva* (separate) | 9 col · 473,404 rows |
 
**Unpivot check:** 23,687 rows × 20 fractions = 473,740 expected rows. The result has 473,404 because unpivot skips the 336 empty cells described above.
 
**Null regions (step 4):** 490 rows were updated. These are the 25 original *"No territorialitzable"* rows multiplied by 20 fractions (500), minus the empty cells that unpivot had already skipped.
 
**Waste groups (`Grup`):**
 
| Group | Collection type | Fractions included |
|---|---|---|
| Fracció resta | Resta (mixed) | Resta a dipòsit (landfill), Resta a incineració, Resta a tractament mecànic biològic, Resta sense desglossar |
| Orgànica | Selectiva | Matèria orgànica, Poda i jardineria, Autocompostatge (home composting) |
| Paper i cartró | Selectiva | Paper i cartró |
| Vidre | Selectiva | Vidre (glass) |
| Envasos | Selectiva | Envasos lleugers (lightweight packaging) |
| Altres selectives | Selectiva | Voluminosos + fusta, RAEE (WEEE), Ferralla, Olis vegetals, Tèxtil, Runes, RPQ, Piles, Medicaments, Altres recollides selectives |
 
That makes 4 mixed fractions and 16 separate fractions (20 in total).
 
## Model settings
 
After *Close & Apply*, the model table `A02` has **473,404 rows and 9 columns**. Year and population are set to *Do not summarize*, so only `Tones` is aggregated.
 