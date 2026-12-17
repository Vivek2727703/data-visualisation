
import pandas as pd
from plotnine import *

# 1. Load and clean the Excel dataset (530,104 valid positive rows)
df = pd.read_excel("Online Retail.xlsx", sheet_name="Online Retail")
clean_df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)].copy()

# 2. Create Revenue, Month, and Region columns
clean_df["Revenue"] = clean_df["Quantity"] * clean_df["UnitPrice"]
clean_df["Month"] = clean_df["InvoiceDate"].dt.to_period("M").dt.to_timestamp()
clean_df["Region"] = clean_df["Country"].apply(
    lambda c: "United Kingdom" if c == "United Kingdom" else "International"
)

# 3. Aggregate monthly revenue and order count for plotting
monthly_sales = (
    clean_df.groupby(["Month", "Region"], as_index=False)
    .agg(Revenue=("Revenue", "sum"), Orders=("InvoiceNo", "nunique"))
)

# Plot 1: Monthly Revenue Trend with Linear Trendline (replaces your first ggplot)
p1 = (
    ggplot(monthly_sales, aes(x="Month", y="Revenue", color="Region"))
    + geom_point(size=3)
    + geom_line(size=1)
    + geom_smooth(method="lm", se=False, linetype="dashed")
    + scale_x_datetime(date_breaks="2 months", date_labels="%b %Y")
    + labs(
        title="Monthly Revenue Trend: UK vs. International Markets",
        x="Month",
        y="Total Revenue (£)",
    )
    + theme_minimal()
    + theme(
        legend_position="top",
        axis_line=element_line(linewidth=0.75),
        axis_line_x=element_line(colour="blue"),
    )
)
p1.save("monthly_revenue_trend.png", width=10, height=5, dpi=300)

# Plot 2: Faceted View by Region (replaces your facet_grid & theme plot)
p2 = (
    ggplot(monthly_sales, aes(x="Month", y="Revenue"))
    + geom_point(mapping=aes(colour="Orders"), size=3)
    + geom_smooth(method="lm", color="blue")
    + scale_color_continuous(name="Unique Orders", cmap_name="viridis")
    + scale_x_datetime(date_breaks="3 months", date_labels="%b %y")
    + facet_grid(". ~ Region", scales="free_y")
    + labs(
        title="Monthly Revenue & Order Volume by Market",
        x="Month",
        y="Revenue (£)",
    )
    + theme_minimal()
    + theme(panel_grid_minor=element_blank())
)
p2.save("faceted_regional_revenue.png", width=11, height=5, dpi=300)

print("Charts saved: monthly_revenue_trend.png and faceted_regional_revenue.png")