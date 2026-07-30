import pandas as pd

# Load the correct sheet
df = pd.read_excel(
    "EV data by country 2026.xlsx",
    sheet_name="EV sales countries",
    header=7
)

# Keep only the required columns
df = df[["region_country", 2020, 2025]].copy()

# Convert sales columns to numeric
df[2020] = pd.to_numeric(df[2020], errors="coerce").fillna(0)
df[2025] = pd.to_numeric(df[2025], errors="coerce").fillna(0)

# List of European countries
europe_countries = [
    "Austria", "Belgium", "Bulgaria", "Croatia", "Cyprus",
    "Czech Republic", "Denmark", "Estonia", "Finland", "France",
    "Germany", "Greece", "Hungary", "Iceland", "Ireland", "Italy",
    "Latvia", "Lithuania", "Luxembourg", "Netherlands", "Norway",
    "Poland", "Portugal", "Romania", "Slovakia", "Slovenia",
    "Spain", "Sweden", "Switzerland", "United Kingdom"
]

results = []

# -----------------------------
# Europe (sum of all countries)
# -----------------------------
europe = df[df["region_country"].isin(europe_countries)]

results.append({
    "Region": "Europe",
    "EV_Sales_2020": europe[2020].sum(),
    "EV_Sales_2025": europe[2025].sum()
})

# -----------------------------
# Individual countries
# -----------------------------
required_regions = [
    "USA",
    "China",
    "India",
    "Japan",
    "Canada",
    "Mexico",
    "Brazil",
    "Argentina",
    "Indonesia",
    "Thailand",
    "Malaysia",
    "Vietnam",
    "Australia",
    "South Africa"
]

for region in required_regions:
    temp = df[df["region_country"] == region]

    results.append({
        "Region": region,
        "EV_Sales_2020": temp[2020].sum(),
        "EV_Sales_2025": temp[2025].sum()
    })

# Create final dataframe
clean_df = pd.DataFrame(results)

# Calculate Growth Percentage
clean_df["Growth_%"] = (
    (clean_df["EV_Sales_2025"] - clean_df["EV_Sales_2020"])
    / clean_df["EV_Sales_2020"] * 100
).round(2)

# Handle division by zero
clean_df["Growth_%"] = clean_df["Growth_%"].replace([float("inf"), -float("inf")], 0).fillna(0)

# Save CSV
clean_df.to_csv(
    "Graph3_EV_Adoption_Growth_2020_2025.csv",
    index=False
)

# Display results
print(clean_df)
print("\nCSV saved successfully as 'Graph3_EV_Adoption_Growth_2020_2025.csv'")