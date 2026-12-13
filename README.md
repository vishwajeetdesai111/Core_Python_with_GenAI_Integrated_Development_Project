# Sales Data Analyzer & Business Summary Generator

A Python/Pandas project that loads sales transactions from CSV or Excel, validates records, calculates revenue, produces business summaries, and exports reports.

## Input format

The input file must contain these columns:

`Order ID, Date, Salesperson, Region, Product, Quantity, Unit Price`

Example: see `data/sample_sales.csv`.

## Setup

```bash
python -m venv .venv
```

Activate the environment:

- Windows PowerShell: `.venv\Scripts\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run

```bash
python sales_analyzer.py data/sample_sales.csv
```

For a different output folder:

```bash
python sales_analyzer.py data/sample_sales.csv --output reports
```

Excel input is also supported:

```bash
python sales_analyzer.py data/sales.xlsx
```

## Generated files

- `reports/sales_analysis_report.xlsx` — workbook with cleaned data, rejected rows, overall summary, product, region, salesperson, daily and monthly reports.
- `reports/cleaned_sales_data.csv` — valid transactions with calculated revenue.
- `reports/rejected_rows.csv` — invalid records and rejection reasons.
- `reports/business_insights.txt` — basic automatically generated business insights.

## Validation rules

- All required columns must exist.
- Order ID, salesperson, region and product cannot be blank.
- Date must be parseable.
- Quantity must be numeric and greater than zero.
- Unit Price must be numeric and non-negative.
- Duplicate Order IDs are rejected (first valid occurrence is retained).
- Revenue = Quantity × Unit Price.

Rows that fail validation are excluded from analysis and written to the rejected-rows report.

## Team allocation

**Participant 1:** input loading, validation, data cleaning and revenue calculation.

**Participant 2:** grouped summaries, rankings, insights, report export, tests and integration.

## Run tests

```bash
pytest -v
```

## Notes

- Revenue and report totals are rounded to two decimal places for display/export.
- The top product and salesperson are ranked by total revenue.
- Daily and monthly totals are based on the transaction date.
