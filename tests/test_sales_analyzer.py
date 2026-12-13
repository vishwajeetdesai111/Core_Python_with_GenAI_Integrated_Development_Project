import pandas as pd
import pytest
from sales_analyzer import clean_and_validate, build_reports, load_sales_data

def sample_frame():
    return pd.DataFrame([
        ["A1", "2026-01-01", "Asha", "North", "Laptop", 2, 100],
        ["A2", "2026-01-01", "Ravi", "South", "Mouse", 3, 10],
        ["A3", "2026-01-02", "Asha", "North", "Mouse", 1, 10],
        ["A3", "2026-01-03", "Ravi", "South", "Mouse", 1, 10],
        ["A4", "bad-date", "Ravi", "South", "Pen", 1, 5],
    ], columns=["Order ID", "Date", "Salesperson", "Region", "Product", "Quantity", "Unit Price"])

def test_revenue_and_validation():
    clean, rejected = clean_and_validate(sample_frame())
    assert len(clean) == 3
    assert len(rejected) == 2
    assert clean["Revenue"].tolist() == [200.0, 30.0, 10.0]
    assert rejected["Rejection Reason"].str.contains("Duplicate|Invalid").all()

def test_summary_totals_and_rankings():
    clean, _ = clean_and_validate(sample_frame())
    reports = build_reports(clean)
    summary = dict(zip(reports["summary"]["Metric"], reports["summary"]["Value"]))
    assert summary["Total Revenue"] == 240.0
    assert summary["Total Orders"] == 3
    assert reports["product"].iloc[0]["Product"] == "Laptop"
    assert reports["salesperson"].iloc[0]["Salesperson"] == "Asha"

def test_empty_data_reports():
    empty = pd.DataFrame(columns=[
        "Order ID", "Date", "Salesperson", "Region", "Product", "Quantity", "Unit Price"
    ])
    reports = build_reports(empty)
    assert reports["summary"].empty

def test_missing_required_column(tmp_path):
    bad_file = tmp_path / "missing_columns.csv"
    pd.DataFrame({"Order ID": ["A1"]}).to_csv(bad_file, index=False)
    with pytest.raises(ValueError, match="Missing required"):
        load_sales_data(bad_file)
