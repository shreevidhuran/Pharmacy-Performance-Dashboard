
# Pharmacy Performance Summary

## 1. Project Overview
This project analyzes synthetic pharmacy sales data using an interactive dashboard built with Python, Pandas, Streamlit, and Plotly.

**Analysis Period:** 1 June 2026 – 5 June 2026

## 2. Key Performance Indicators

| KPI | Result |
|---|---:|
| Total Revenue | ₹54,260 |
| Units Sold | 1,165 |
| Transactions | 10 |
| Unique Products | 10 |
| Valid Records | 10 |
| Records with Issues | 0 |

## 3. Sales Performance

The total recorded sales revenue was ₹54,260 across 10 transactions.

The highest daily revenue was recorded on 5 June 2026, amounting to ₹18,610.

The leading revenue-generating product was Vitamin D3 60k, contributing ₹15,750, approximately 29.03% of total revenue.

## 4. Branded vs Generic Performance

| Product Type | Revenue | Units Sold |
|---|---:|---:|
| Branded | ₹36,175 | 360 |
| Generic | ₹18,085 | 805 |

Branded products generated higher total revenue, while generic products recorded higher unit sales.

## 5. Product Category Performance

| Category | Revenue |
|---|---:|
| Supplement | ₹15,750 |
| Cardiovascular | ₹12,100 |
| Antibiotic | ₹11,625 |
| Analgesic | ₹5,110 |
| Gastrointestinal | ₹4,275 |
| Antidiabetic | ₹3,000 |
| Antihistamine | ₹2,400 |

## 6. Data Quality Findings

- All 10 transaction records passed the implemented validation checks.
- No missing values were identified.
- No duplicate transaction IDs were identified.
- Quantity and unit price calculations matched recorded revenue.
- Date fields were successfully parsed.

## 7. Business Observations

1. Vitamin D3 60k generated the highest product revenue.
2. Generic products contributed more units sold than branded products.
3. Supplements generated the highest category revenue.
4. The final recorded date had the highest daily revenue.

## 8. Data Limitations

- Product cost information was not supplied; therefore, gross margin and profit cannot be calculated.
- Stock quantity and reorder-level fields were unavailable; actual inventory priorities cannot be established.
- The five-day dataset is insufficient for reliable long-term or year-over-year growth analysis.

## 9. Conclusion

The dashboard provides a simple overview of pharmacy revenue, sales volume, product contribution, category performance, and branded versus generic performance.

The validation results indicate that all supplied records passed the implemented checks.

This project demonstrates basic healthcare and pharmacy data analytics using a reproducible Python workflow.

**Tools:** Python, Pandas, Streamlit, Plotly.

**Disclaimer:** This project uses fictional operational pharmacy sales data for educational purposes. It does not provide medical recommendations.
