import pandas as pd
from pathlib import Path

# Locate the CSV relative to the Python script
file_path = Path(__file__).parent / "restaurant.csv"

# Extract data
df = pd.read_csv(file_path)

# Display the first five records
print(df.head())

# Display total number of records
print("Total records:", len(df))


# Display column names
print("\nColumn names:")
print(df.columns.tolist())

# Check data types
print("\nData types:")
print(df.dtypes)

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate records:")
print(df.duplicated().sum())

# Display summary statistics
print("\nSummary statistics:")
print(df.describe())

# Remove unnecessary index column
df = df.drop(columns=["Unnamed: 0"])

print("\nColumns after transformation:")
print(df.columns.tolist())

print("\nDuplicate restaurant IDs:")
print(df["id"].duplicated().sum())

df["name"] = df["name"].str.strip()
df["city"] = df["city"].str.strip()
df["cuisine"] = df["cuisine"].str.strip()
df["address"] = df["address"].str.strip()

print("\nRating values:")
print(df["rating"].value_counts(dropna=False).head(20))

print("\nRating count values:")
print(df["rating_count"].value_counts(dropna=False).head(20))

print("\nCost values:")
print(df["cost"].value_counts(dropna=False).head(20))

# Convert rating to numeric
df["rating"] = pd.to_numeric(
    df["rating"],
    errors="coerce"
)

print("\nTransformed ratings:")
print(df["rating"].head(10))

# Define rating count mapping
rating_mapping = {
    "20+ ratings": 20,
    "50+ ratings": 50,
    "100+ ratings": 100,
    "500+ ratings": 500,
    "1K+ ratings": 1000,
    "5K+ ratings": 5000,
    "10K+ ratings": 10000
}

# Create a numeric rating count column
df["rating_count_min"] = (
    df["rating_count"]
    .map(rating_mapping)
    .astype("Int64")
)

# Remove currency formatting
df["cost"] = (
    df["cost"]
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip()
)

# Convert cost to numeric
df["cost"] = pd.to_numeric(
    df["cost"],
    errors="coerce"
)

print("\nData types after transformation:")
print(df.dtypes)

print("\nMissing values after transformation:")
print(df.isnull().sum())

print("\nSummary statistics after transformation:")
print(df.describe())

print("\nTotal records after transformation:")
print(len(df))

# 1. Import libraries
import pandas as pd
from pathlib import Path

# 2. Extract CSV
file_path = Path(__file__).parent / "restaurant.csv"
df = pd.read_csv(file_path)

# 3. Data profiling
# Your existing profiling code

# 4. Remove unnecessary columns
df = df.drop(columns=["Unnamed: 0"])

# 5. Clean text columns
# Your existing strip() code

# 6. Transform rating
df["rating"] = pd.to_numeric(
    df["rating"],
    errors="coerce"
)

# 7. Transform rating count
rating_mapping = {
    "20+ ratings": 20,
    "50+ ratings": 50,
    "100+ ratings": 100,
    "500+ ratings": 500,
    "1K+ ratings": 1000,
    "5K+ ratings": 5000,
    "10K+ ratings": 10000
}

df["rating_count_min"] = (
    df["rating_count"]
    .map(rating_mapping)
    .astype("Int64")
)

print(df[["rating_count", "rating_count_min"]].head(10))

# Create a cleaned numeric cost column
df["cost_numeric"] = (
    df["cost"]
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip()
)

# Convert string to numeric
df["cost_numeric"] = pd.to_numeric(
    df["cost_numeric"],
    errors="coerce"
)

# Compare original and transformed values
print("\nCost transformation:")
print(df[["cost", "cost_numeric"]].head(10))

# Data quality validation

if df["id"].isnull().any():
    raise ValueError("Restaurant ID cannot be NULL")

if df["id"].duplicated().any():
    raise ValueError("Duplicate restaurant IDs found")

if ((df["rating"] < 0) | (df["rating"] > 5)).any():
    raise ValueError("Invalid restaurant rating found")

if (df["cost_numeric"] < 0).any():
    raise ValueError("Negative restaurant cost found")

print("\nAll data quality checks passed")
print("\nFinal data types:")
print(df.dtypes)

print("\nFinal missing values:")
print(df.isnull().sum())

print("\nFinal record count:")
print(len(df))

print("\nFinal summary statistics:")
print(df.describe())

print("\nTop 10 highest restaurant costs:")

print(
    df[["id", "name", "city", "cost", "cost_numeric"]]
    .sort_values("cost_numeric", ascending=False)
    .head(10)
)

# Define output file path
output_path = Path(__file__).parent / "restaurants_cleaned.csv"

# Export transformed data
df.to_csv(output_path, index=False)

print("\nCleaned data exported successfully")
print("Output file:", output_path)
print("Total exported records:", len(df))