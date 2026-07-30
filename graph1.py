import pandas as pd

# Read the sheet
df = pd.read_excel(
    "production_sales_figures_en_202605.xlsx",
    sheet_name="Sales by country or region",
    header=None
)

# Annual total columns
COL_2024 = 34
COL_2025 = 59

# Row numbers (0-based index)
rows = {
    "USA": 6,
    "Canada": 7,
    "Mexico": 8,
    "Brazil": 11,
    "Argentina": 12,
    "Europe": 14,
    "China": 22,
    "Indonesia": 23,
    "Thailand": 24,
    "Malaysia": 27,
    "Vietnam": 29,
    "India": 31,
    "Japan": 33,
    "Australia": 35,
    "South Africa": 41
}

records = []

for region, row in rows.items():

    sales_2024 = pd.to_numeric(df.iloc[row, COL_2024], errors="coerce")
    sales_2025 = pd.to_numeric(df.iloc[row, COL_2025], errors="coerce")

    if pd.notna(sales_2024) and sales_2024 != 0:
        growth = ((sales_2025 - sales_2024) / sales_2024) * 100
    else:
        growth = None

    records.append({
        "Region": region,
        "Sales_2024": sales_2024,
        "Sales_2025": sales_2025,
        "Growth_%": round(growth, 2) if growth is not None else None
    })

# Create DataFrame
clean_df = pd.DataFrame(records)

# Save CSV
clean_df.to_csv(
    "Graph1_Regional_Sales_Growth_2024_2025.csv",
    index=False
)

print(clean_df)

print("\nCSV created successfully!")