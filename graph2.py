import pandas as pd

# Load the Electrified Vehicle sheet
file_name = "production_sales_figures_en_202605.xlsx"

df = pd.read_excel(
    file_name,
    sheet_name="Sales of Electrified vehicle",
    header=None
)

# 2025 Annual Total column (AK)
COL_2025 = 37

# Rows containing Worldwide Sales for each EV type
rows = {
    "HEV": 4,   # Excel row 5 -> pandas index 4
    "PHEV": 18, # Excel row 19 -> pandas index 18
    "FCEV": 25, # Excel row 26 -> pandas index 25
    "BEV": 32   # Excel row 33 -> pandas index 32
}

records = []

for ev_type, row in rows.items():
    sales = pd.to_numeric(df.iloc[row, COL_2025], errors="coerce")

    records.append({
        "EV_Type": ev_type,
        "Global_Sales_2025": sales
    })

clean_df = pd.DataFrame(records)

# Save CSV
clean_df.to_csv(
    "Graph2_EV_Type_Sales_2025.csv",
    index=False
)

print(clean_df)
print("\nCSV created successfully!")