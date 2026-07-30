import pandas as pd

# Read the Excel file
file_path = "production_sales_figures_en_202605.xlsx"

df = pd.read_excel(
    file_path,
    sheet_name="Sales by country or region",
    header=None
)

# Locate the India row
india_row = df[df.iloc[:, 2].astype(str).str.contains("India", case=False, na=False)].iloc[0]

# Row containing year labels
year_row = df.iloc[2]

# Years required
years = [2022, 2023, 2024, 2025]

sales = []

for year in years:
    # Find the column corresponding to the year
    col = year_row[year_row == year].index[0]
    sales.append(india_row[col])

# Create cleaned dataframe
clean_df = pd.DataFrame({
    "Year": years,
    "Toyota Sales": sales
})

# Save the cleaned data
clean_df.to_csv("Toyota_India_Sales_2022_2025.csv", index=False)

print(clean_df)