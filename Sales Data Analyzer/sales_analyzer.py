"""Sales Data Analyzer & Business Summary Generator."""
from __future__ import annotations

import argparse
import logging
from pathlib import Path
import pandas as pd
import numpy as np

REQUIRED_COLUMNS = [
    "Order ID", "Date", "Salesperson", "Region", "Product", "Quantity", "Unit Price"
]
TEXT_COLUMNS = ["Order ID", "Salesperson", "Region", "Product"]


def setup_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )


def load_sales_data(file_path: str | Path) -> pd.DataFrame:
    """Load sales transactions from CSV or Excel."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {path}")

    suffix = path.suffix.lower()
    try:
        if suffix == ".csv":
            df = pd.read_csv(path)
        elif suffix in {".xlsx", ".xls"}:
            df = pd.read_excel(path)
        else:
            raise ValueError("Unsupported file format. Please use CSV or XLSX.")
    except (pd.errors.ParserError, ImportError, OSError) as exc:
        raise ValueError(f"Could not read input file: {exc}") from exc

    # Normalize headers while preserving the expected display names.
    df.columns = [str(col).strip() for col in df.columns]
    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required column(s): {', '.join(missing)}")
    return df[REQUIRED_COLUMNS].copy()


def clean_and_validate(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Clean valid transactions and return (clean_data, rejected_rows).
    Invalid rows are retained in rejected_rows with a Rejection Reason.
    """
    work = df.copy()
    original_index = work.index
    reasons = pd.Series("", index=original_index, dtype="object")

    for col in TEXT_COLUMNS:
        work[col] = work[col].astype("string").str.strip()
        bad = work[col].isna() | work[col].eq("")
        reasons.loc[bad & reasons.eq("")] = f"Missing {col}"

    parsed_dates = pd.to_datetime(work["Date"], errors="coerce")
    bad_dates = parsed_dates.isna()
    reasons.loc[bad_dates & reasons.eq("")] = "Invalid or missing Date"
    work["Date"] = parsed_dates

    work["Quantity"] = pd.to_numeric(work["Quantity"], errors="coerce")
    work["Unit Price"] = pd.to_numeric(work["Unit Price"], errors="coerce")

    bad_qty = work["Quantity"].isna() | (work["Quantity"] <= 0)
    reasons.loc[bad_qty & reasons.eq("")] = "Quantity must be a positive number"

    bad_price = work["Unit Price"].isna() | (work["Unit Price"] < 0)
    reasons.loc[bad_price & reasons.eq("")] = "Unit Price must be a non-negative number"

    duplicate = work["Order ID"].duplicated(keep="first")
    reasons.loc[duplicate & reasons.eq("")] = "Duplicate Order ID"

    work["Revenue"] = work["Quantity"] * work["Unit Price"]
    work["Revenue"] = work["Revenue"].round(2)

    valid_mask = reasons.eq("")
    clean = work.loc[valid_mask].copy().reset_index(drop=True)
    rejected = work.loc[~valid_mask].copy()
    rejected["Rejection Reason"] = reasons.loc[~valid_mask]
    rejected = rejected.reset_index(drop=True)

    clean["Date"] = pd.to_datetime(clean["Date"])
    return clean, rejected


def build_reports(clean: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Create summary, product, region, salesperson, daily and monthly reports."""
    if clean.empty:
        empty = pd.DataFrame()
        return {name: empty.copy() for name in
                ["summary", "product", "region", "salesperson", "daily", "monthly"]}

    total_revenue = round(float(clean["Revenue"].sum()), 2)
    total_orders = int(clean["Order ID"].nunique())
    total_units = int(clean["Quantity"].sum())

    summary = pd.DataFrame({
        "Metric": ["Total Revenue", "Total Orders", "Units Sold", "Average Order Value"],
        "Value": [
            total_revenue,
            total_orders,
            total_units,
            round(total_revenue / total_orders, 2) if total_orders else 0
        ]
    })

    product = (clean.groupby("Product", as_index=False)
               .agg(Total_Quantity=("Quantity", "sum"),
                    Total_Revenue=("Revenue", "sum"),
                    Orders=("Order ID", "nunique"))
               .sort_values(["Total_Revenue", "Total_Quantity"], ascending=False))
    product["Total_Revenue"] = product["Total_Revenue"].round(2)

    region = (clean.groupby("Region", as_index=False)
              .agg(Total_Orders=("Order ID", "nunique"),
                   Total_Quantity=("Quantity", "sum"),
                   Total_Revenue=("Revenue", "sum"))
              .sort_values("Total_Revenue", ascending=False))
    region["Total_Revenue"] = region["Total_Revenue"].round(2)

    salesperson = (clean.groupby("Salesperson", as_index=False)
                   .agg(Total_Orders=("Order ID", "nunique"),
                        Total_Quantity=("Quantity", "sum"),
                        Total_Revenue=("Revenue", "sum"))
                   .sort_values("Total_Revenue", ascending=False))
    salesperson["Total_Revenue"] = salesperson["Total_Revenue"].round(2)

    daily = (clean.assign(Date=clean["Date"].dt.strftime("%Y-%m-%d"))
             .groupby("Date", as_index=False)
             .agg(Total_Orders=("Order ID", "nunique"),
                  Total_Revenue=("Revenue", "sum"))
             .sort_values("Date"))
    daily["Total_Revenue"] = daily["Total_Revenue"].round(2)

    monthly = (clean.assign(Month=clean["Date"].dt.to_period("M").astype(str))
               .groupby("Month", as_index=False)
               .agg(Total_Orders=("Order ID", "nunique"),
                    Total_Revenue=("Revenue", "sum"))
               .sort_values("Month"))
    monthly["Total_Revenue"] = monthly["Total_Revenue"].round(2)

    return {
        "summary": summary, "product": product, "region": region,
        "salesperson": salesperson, "daily": daily, "monthly": monthly
    }


def create_business_insights(reports: dict[str, pd.DataFrame]) -> list[str]:
    """Generate simple insights from the report tables."""
    insights = []
    products = reports["product"]
    people = reports["salesperson"]
    regions = reports["region"]
    if products.empty:
        return ["No valid transactions were available for analysis."]
    top_product = products.iloc[0]
    insights.append(
        f"Top product by revenue: {top_product['Product']} "
        f"(revenue: {top_product['Total_Revenue']:.2f})."
    )
    if not people.empty:
        top_person = people.iloc[0]
        insights.append(
            f"Top salesperson by revenue: {top_person['Salesperson']} "
            f"(revenue: {top_person['Total_Revenue']:.2f})."
        )
    if not regions.empty:
        top_region = regions.iloc[0]
        insights.append(
            f"Highest-revenue region: {top_region['Region']} "
            f"(revenue: {top_region['Total_Revenue']:.2f})."
        )
    return insights


def export_reports(
    clean: pd.DataFrame,
    rejected: pd.DataFrame,
    reports: dict[str, pd.DataFrame],
    output_dir: str | Path
) -> Path:
    """Export cleaned data, rejected rows and all report sheets to Excel and CSV."""
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    clean.to_csv(out / "cleaned_sales_data.csv", index=False)
    rejected.to_csv(out / "rejected_rows.csv", index=False)

    with pd.ExcelWriter(out / "sales_analysis_report.xlsx", engine="openpyxl") as writer:
        clean.to_excel(writer, sheet_name="Cleaned Data", index=False)
        rejected.to_excel(writer, sheet_name="Rejected Rows", index=False)
        for name, report in reports.items():
            report.to_excel(writer, sheet_name=name.title()[:31], index=False)

    with (out / "business_insights.txt").open("w", encoding="utf-8") as handle:
        for number, insight in enumerate(create_business_insights(reports), start=1):
            handle.write(f"{number}. {insight}\n")

    return out


def run_analysis(input_file: str | Path, output_dir: str | Path = "reports"):
    setup_logging()
    raw = load_sales_data(input_file)
    clean, rejected = clean_and_validate(raw)
    reports = build_reports(clean)
    export_reports(clean, rejected, reports, output_dir)
    logging.info("Loaded %d rows; accepted %d; rejected %d.",
                 len(raw), len(clean), len(rejected))
    logging.info("Reports saved to: %s", output_dir)
    return clean, rejected, reports


def main():
    parser = argparse.ArgumentParser(
        description="Analyze sales transactions and export business reports."
    )
    parser.add_argument("input", help="Path to sales CSV or XLSX file")
    parser.add_argument("--output", default="reports", help="Output folder (default: reports)")
    args = parser.parse_args()
    run_analysis(args.input, args.output)


if __name__ == "__main__":
    main()
