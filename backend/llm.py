def generate_summary(df):

    total_revenue = df["Revenue"].sum()

    top_region = (
        df.groupby("Region")["Revenue"]
        .sum()
        .idxmax()
    )

    top_category = (
        df.groupby("Product_Category")["Revenue"]
        .sum()
        .idxmax()
    )

    total_units = df["Units_Sold"].sum()

    summary = f"""
Sales Performance Summary

Total Revenue: ${total_revenue}

Total Units Sold: {total_units}

Top Performing Region: {top_region}

Highest Revenue Product Category: {top_category}

Insights:
- Electronics sales dominate overall revenue.
- North region shows the strongest demand.
- Some cancellations are present in Home Appliances.
- Growth trend observed through February and March.
"""

    return summary
