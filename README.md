# Municipal Waste in Catalonia (2000–2024) – Power BI Dashboard

Power BI report analyzing the evolution of municipal waste and separate collection in Catalonia, built with open data from the Government of Catalonia.

![Dashboard](images/dashboard.png)

## Key findings

- **Separate collection grew from 14% (2000) to 49.2% (2024)**, almost matching mixed waste.
- Over the whole period, **mixed waste still accounts for 63.7%** of all municipal waste.
- **Barcelonès collects 22%** of Catalonia's separately collected tonnes, but in relative terms it separates less (31%) than regions like **Osona (53%)**.
- Total waste generation peaked in **2007 (4.3 million tonnes)**.

## Data source

- **Dataset:** [Estadístiques de residus municipals](https://analisi.transparenciacatalunya.cat/d/69zu-w48s) – Transparència Catalunya (Departament de Territori, Habitatge i Transició Ecològica)
- **Connection:** OData V4 feed
- **Size:** 23,687 rows (municipality × year), 33 columns
- **License:** open data, see the [terms of use](https://administraciodigital.gencat.cat/ca/dades/dades-obertes/informacio-practica/llicencies/)

## What I did

1. **Data cleaning (Power Query):** data types, trimming, null handling and duplicate checks.
2. **Data modeling:** unpivoted 20 waste fractions into a long format (473,404 rows), grouped them into categories and classified each one as *separate* or *mixed* collection.
3. **DAX measures:** total tonnes, separately collected tonnes and separate collection rate.
4. **Validation:** results cross-checked with Python on the raw CSV, matching exactly.
5. **Report design:** conclusion-driven titles, a recycling-bin color palette and an interactive period filter.

Details in [`docs/power_query_steps.md`](docs/power_query_steps.md) and [`docs/dax_measures.md`](docs/dax_measures.md).

## Repository structure

```
├── README.md
├── Residus_Catalunya.pbix
├── images/
│   └── dashboard.png
└── docs/
    ├── dax_measures.md
    └── power_query_steps.md
```

## Tools

Power BI Desktop · Power Query (M) · DAX · Python

## Author

**Laia Mestres Güell** – Project developed for the Master in Artificial Intelligence and Big Data.
[LinkedIn](https://www.linkedin.com/in/laia-mestres)