
# Tata Group Data Visualisation — Empowering Business with Effective Insights

This repository contains my Tableau packaged workbook, exported visuals, and supplementary Python exploratory analysis from the **Tata Group Data Visualisation** virtual job simulation on **Forage**.

## Project Overview
Analyzed an online retail transactional dataset spanning **December 2010 to December 2011** (541,909 raw rows across 8 columns and 38 countries, recorded in **British Pounds Sterling (£ / GBP)**) to support executive decision-making for the CEO and CMO.

## Data Cleaning & Preparation

### In Tableau (Primary Deliverables)
Applied using Data Source filters and calculated fields:
- Excluded returns and cancellations: `Quantity >= 1`
- Excluded bad-debt/price anomalies: `Unit Price >= 0`
- Created calculated metric: `Revenue = [Quantity] * [Unit Price]`
- Converted `Customer ID` to a discrete dimension and excluded `Null` guest checkouts for customer-level ranking.

### In Python (Supplementary Analysis)
Applied strict positive filtering in `1.py`:
- Filtered `Quantity > 0` and `UnitPrice > 0`, yielding **530,104 valid positive rows**.
- Engineered `Revenue`, `Month`, and `Region` (`United Kingdom` vs. `International`) columns for comparative time-series modeling.

## Business Questions & Visuals Included

### 1. Monthly Revenue Trend (2011) — CEO
- **Question:** How did our monthly revenue trend across 2011, and are there seasonal patterns we should plan for?
- **Visual:** Time-series line chart (`Question 1`)
- **Key Takeaway:** Revenue remained relatively steady from January through August (~£680k–£840k/month) before surging in Q4 and peaking in **November 2011 at ~£1.51M**. (December appears lower at ~£638k only because the dataset ends on December 9th.) Inventory, warehouse capacity, and marketing spend should be locked in ahead of September to prevent stockouts.

### 2. Top 10 Non-UK Markets: Revenue & Volume — CMO
- **Question:** Outside the United Kingdom, which top 10 countries generate the highest revenue, and how does their unit volume compare?
- **Visual:** Dual-axis combo chart (`Question 2` — Orange bars for Revenue, Blue line for Quantity)
- **Key Takeaway:** Combined, the top 10 non-UK markets generate **~£1.38M**. **Netherlands** leads (~£285k, ~200k units), closely followed by **EIRE** (~£283k, ~147k units), **Germany** (~£229k), and **France** (~£210k). EIRE achieves nearly the same revenue as the Netherlands with far fewer units, signaling higher-value orders versus bulk volume.

### 3. Top 10 Revenue-Generating Customers — CMO
- **Question:** Who are our top 10 identified customers by revenue, and how concentrated is our revenue among them?
- **Visual:** Descending bar chart (`Question 3`, excluding `Null` guest checkouts)
- **Key Takeaway:** **Customer 14646** leads (~£280k), followed by **Customer 18102** (~£260k) and **Customer 17450** (~£195k), stepping down to ~£77k at #10 (`Customer 12346`). The top three accounts alone drive over **£730k**, making dedicated account management and VIP retention incentives a priority.

### 4. Global Demand Outside the UK — CEO
- **Question:** Which countries outside the United Kingdom show the strongest product demand to guide international expansion?
- **Visual:** Filled world map (`Question 4`, shaded by unit quantity across 37 non-UK countries)
- **Key Takeaway:** Demand clusters heavily in **Western Europe** and **Australia**, with smaller organic traction in secondary markets like **Switzerland, Spain, Sweden, and Japan**. Scaling core European hubs first, followed by targeted pilot campaigns in those proven secondary markets, offers the lowest-risk expansion path.

## Bonus: Python Exploratory Analysis (`1.py`)
In addition to the Tableau deliverables, I built a Python script using `pandas` and `plotnine` to compare UK vs. International performance with linear regression trendlines and order-volume mapping:
- **`monthly_revenue_trend.png`**: Monthly revenue line plot comparing UK vs. International markets with dashed linear trendlines.
- **`faceted_regional_revenue.png`**: Faceted scatter plot with linear smoothing mapping monthly revenue against unique order counts (`InvoiceNo`) across both market segments.

## Repository Contents
- `Tata_Data_Visualization.twbx` — Packaged Tableau workbook with all filters, calculated fields, and four worksheets (`Question 1` to `Question 4`)
- Exported `.png` screenshots of the four Tableau charts
- `1.py` — Python script for UK vs. International exploratory analysis
- `monthly_revenue_trend.png` & `faceted_regional_revenue.png` — Exported Python visuals

## Tools & Technologies
- **Tableau Desktop** (Data cleaning, calculated fields, dual-axis & geographic visualization)
- **Python** (`pandas`, `plotnine`)
- **Microsoft Excel** (`Online Retail.xlsx` source dataset)
