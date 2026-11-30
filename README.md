# Superstore Sales Analytics Dashboard

Executive retail performance dashboard and SQL validation suite evaluating sales trajectory, regional profitability, category margins, and discount sensitivity across 9,994 US retail orders (2014–2017).

- **Maintainer:** R Vikram
- **Artifacts:** Power BI (`Superstore_Sales_Dashboard.pbix`), 3-page PDF export (`Superstore_Sales_Dashboard.pdf`), SQL suite (`SQL/superstore_analytics.sql`)

---

## Project Overview

Top-line revenue growth in multi-region retail often masks margin erosion caused by unconstrained promotional discounting. This project pairs an interactive 3-page Power BI executive dashboard with a zero-division-safe SQL analytics suite to answer:
1. Which US regions and states generate sustainable net profit versus operational losses?
2. Why does the Furniture category produce only a **2.49%** profit margin despite **$742K** in gross sales?
3. How do discount tiers above 20% impact net profitability?
4. How do fulfillment ship modes affect order volume and transit time?

---

## Key Features

- **3-page Power BI executive report** — Performance Overview, Monthly Sales Trends & Seasonality, and Regional & State Profitability.
- **Verified DAX measures** — documented formulas for Total Sales, Total Profit, Profit Margin %, Total Orders, and Average Order Value ([Documentation/DAX_Measures.md](Documentation/DAX_Measures.md)).
- **SQL validation suite** — DDL, KPI rollups, regional rankings, loss-leader diagnostics, and discount-bracket elasticity ([SQL/superstore_analytics.sql](SQL/superstore_analytics.sql)) with `NULLIF(..., 0)` division guards.
- **Automated SQLite test suite** — verifies DDL, KPI aggregations, and zero-division safety ([tests/test_superstore_sql.py](tests/test_superstore_sql.py)).

---

## Architecture

```mermaid
flowchart LR
    A["Sample Superstore (9,994 Rows)"] --> B["Data Prep (YYYY-MM-DD, Decimal Casts)"]
    B --> C["Power BI Star Schema & DAX Measures"]
    B --> D["SQL Analytics Suite (SQL/superstore_analytics.sql)"]
    C --> E["3-Page Executive Dashboard (.pbix / .pdf)"]
    D --> F["SQLite Verification Tests (pytest)"]
```

---

## Executive Scorecard Preview

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│ SUPERSTORE SALES & COMMERCIAL ANALYTICS                 2014–2017 (9,994 Tx) │
├────────────────────────┬────────────────────────┬────────────────────────────┤
│ Total Sales:  $2.30M   │ Net Profit:  $286.40K  │ Profit Margin:   12.47%    │
│ Total Orders:  5,009   │ Units Sold:   37,873   │ Avg Order Value: $458.61   │
├────────────────────────┴────────────────────────┴────────────────────────────┤
│ Category Margin Leaders & Bleeds                                             │
│  [Technology]      Sales: $836.2K | Profit: $145.5K | Margin: 17.40%  [OK]   │
│  [Office Supplies] Sales: $719.0K | Profit: $122.5K | Margin: 17.04%  [OK]   │
│  [Furniture]       Sales: $742.0K | Profit:  $18.5K | Margin:  2.49%  [WARN] │
│   └─ Tables: -$17,725 (avg 26.1% discount) | Bookcases: -$3,473              │
└──────────────────────────────────────────────────────────────────────────────┘
```

---

## Dashboard Screenshots

### Page 1: Superstore Performance Overview
![Performance Overview](Screenshots/01_superstore_performance_overview.png)

### Page 2: Monthly Sales Trends & Seasonality
![Monthly Sales Trends](Screenshots/02_sales_trend_monthly_analysis.png)

### Page 3: Regional Sales & State Profitability
![Regional Sales Analysis](Screenshots/03_regional_sales_state_analysis.png)

Full PDF export: [Superstore_Sales_Dashboard.pdf](Superstore_Sales_Dashboard.pdf) · Business findings: [Documentation/Superstore_Insights.md](Documentation/Superstore_Insights.md)

---

## Repository Structure

```text
Superstore-Sales-Analytics/
├── README.md
├── DATASET_GUIDE.md
├── Superstore_Sales_Dashboard.pbix
├── Superstore_Sales_Dashboard.pdf
├── .gitignore
├── Documentation/
│   ├── DAX_Measures.md
│   └── Superstore_Insights.md
├── SQL/
│   └── superstore_analytics.sql
├── Screenshots/
│   ├── 01_superstore_performance_overview.png
│   ├── 02_sales_trend_monthly_analysis.png
│   └── 03_regional_sales_state_analysis.png
└── tests/
    └── test_superstore_sql.py
```

---

## Setup & Usage

1. Clone the repository and open `Superstore_Sales_Dashboard.pbix` in Power BI Desktop, or inspect `Superstore_Sales_Dashboard.pdf` directly.
2. See [DATASET_GUIDE.md](DATASET_GUIDE.md) for dataset acquisition and column definitions.
3. Run `SQL/superstore_analytics.sql` against PostgreSQL, MySQL, or SQL Server (note: the final `DATEDIFF` query uses `DATEDIFF(day, order_date, ship_date)` syntax).

---

## Testing

```bash
python -m py_compile tests/test_superstore_sql.py
pytest -v
```

`tests/test_superstore_sql.py` executes the DDL and aggregation queries against an in-memory SQLite database and verifies `NULLIF(SUM(sales), 0)` zero-division safety.

---

## Contact

- **Maintainer:** R Vikram — [GitHub](https://github.com/VIKRAM-1318) · `rv367629@gmail.com`
