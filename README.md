
# Pharmacy Performance Dashboard

## Project Overview
An interactive pharmacy sales analytics dashboard developed using Python, Pandas, Streamlit, and Plotly.

The project analyzes fictional pharmacy sales records to understand revenue trends, product performance, category contribution, and branded versus generic sales.

## Objectives
- Validate pharmacy sales records.
- Calculate revenue and sales KPIs.
- Analyze daily revenue trends.
- Compare branded and generic products.
- Identify top-performing products and categories.
- Document data limitations.

## Technologies
- Python
- Pandas
- Streamlit
- Plotly
- CSV

## Project Files

```text
Pharmacy-Performance-Dashboard/
│
├── pharmacy_sales_sample.csv
├── app.py
├── README.md
└── PHARMACY_PERFORMANCE_SUMMARY.md
```

## Dashboard Features
1. Interactive category filters.
2. Store location filters.
3. Branded and generic filters.
4. Revenue and units sold KPIs.
5. Daily revenue trend.
6. Product revenue analysis.
7. Category contribution chart.
8. Branded versus generic comparison.
9. Data quality report.
10. CSV report downloads.

## Installation

Install dependencies:

```bash
python -m pip install streamlit pandas plotly
```

## Run Dashboard

```bash
python -m streamlit run app.py
```

## Validation Results

| Metric | Result |
|---|---:|
| Original Records | 10 |
| Valid Records | 10 |
| Records with Issues | 0 |
| Total Revenue | ₹54,260 |
| Units Sold | 1,165 |
| Transactions | 10 |

## Data Limitations

The supplied dataset does not contain product cost or stock quantity fields.

Therefore:
- Gross margin cannot be calculated.
- Actual inventory reorder priorities cannot be established.
- Long-term sales growth cannot be reliably measured from the five-day dataset.

No unsupported clinical or financial claims are made.

## Conclusion

The project demonstrates basic pharmacy sales analysis, data validation, and interactive business intelligence using Python.

## Disclaimer

This project uses fictional pharmacy sales data for educational purposes only.
