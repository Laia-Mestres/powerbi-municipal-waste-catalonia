# Municipal Waste in Catalonia (2000–2024) – Power BI Dashboard
 
Power BI report analyzing the evolution of municipal waste and separate collection in Catalonia, built with open data from the Government of Catalonia.
 
![Dashboard](images/dashboard.png)
 
## Key findings
 
- **Separate collection grew from 14.0% (2000) to 49.2% (2024)**. In 2024 it was almost level with mixed waste (49.2% vs 50.8%).
- Over the whole 2000–2024 period, **mixed waste still accounts for 63.7%** of all municipal waste.
- **Barcelonès collected 22% of Catalonia's separately collected tonnes over 2000–2024**, but its own separate collection rate (31%) was much lower than in regions like **Osona (53%)**.
- Total waste generation peaked in **2007 (4.3 million tonnes)**. It fell to 3.6 million in 2013 and has stayed between 3.6 and 4.0 million tonnes since then.
## Data source
 
- **Dataset:** [Estadístiques de residus municipals](https://analisi.transparenciacatalunya.cat/d/69zu-w48s) – Transparència Catalunya (Departament de Territori, Habitatge i Transició Ecològica)
- **Connection:** OData V4 feed (the report refreshes straight from the public API)
- **Size:** 23,687 rows (municipality × year), 33 columns
- **License:** open data, see the [terms of use](https://administraciodigital.gencat.cat/ca/dades/dades-obertes/informacio-practica/llicencies/)
## What I did
 
1. **Data cleaning (Power Query):** set data types, trimmed text, handled nulls and checked for duplicates.
2. **Data modeling:** removed pre-calculated columns to avoid double counting, unpivoted 20 waste fractions into a long format (473,404 rows), grouped them into 6 categories and classified each one as *separate* or *mixed* collection.
3. **DAX measures:** total tonnes, separately collected tonnes and separate collection rate.
4. **Validation:** cross-checked the results with a Python script on the raw CSV. They matched exactly.
5. **Report design:** conclusion-driven titles, a recycling-bin color palette and an interactive period filter.
Details in [`docs/power_query_steps.md`](docs/power_query_steps.md) and [`docs/dax_measures.md`](docs/dax_measures.md).
 
## How to open
 
1. Download `Residus_Catalunya.pbix` and open it with [Power BI Desktop](https://www.microsoft.com/power-platform/products/power-bi/desktop) (free, Windows).
2. Click **Refresh** to load the latest data from the OData feed. No credentials are needed (anonymous access).
To run the validation script (Python 3 + pandas), download the dataset as CSV from the link above and run:
 
```bash
pip install pandas
python validation/validate_measures.py path/to/dataset.csv
```
 
## Limitations and next steps
 
- The model is a single flat table. A star schema (dimension tables for municipality, waste fraction and year) would scale better and make the relationships clearer.
- Possible extra measures: kg per inhabitant, year-over-year change and ranking of regions.
- The analysis covers quantities collected, not what was actually recycled after sorting.
## Repository structure
 
```
├── README.md
├── Residus_Catalunya.pbix
├── images/
│   └── dashboard.png
├── validation/
│   └── validate_measures.py
└── docs/
    ├── dax_measures.md
    └── power_query_steps.md
```
 
## Tools
 
Power BI Desktop · Power Query (M) · DAX · Python (pandas)
 
## Author
 
**Laia Mestres Güell** – Project developed for the *Applied Big Data* module of the Master in Artificial Intelligence and Big Data.
[LinkedIn](https://www.linkedin.com/in/laia-mestres)
 