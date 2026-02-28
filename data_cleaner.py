import pandas as pd
import numpy as np

# Load the raw CSV data
print("Loading data...")
df = pd.read_csv('sales_data.csv', encoding='latin-1')
print(f"Original data: {len(df)} rows")

# Data cleaning steps
print("Cleaning data...")

# Remove duplicate rows
df = df.drop_duplicates()

# Remove rows with missing values
df = df.dropna()

# Convert date column to datetime format
df['Date'] = pd.to_datetime(df['Date'])

# Remove any negative quantities
df = df[df['Quantity'] > 0]

# Remove any zero or negative prices
df = df[df['Price'] > 0]

# Sort by date
df = df.sort_values('Date')

# Reset index
df = df.reset_index(drop=True)

print(f"Cleaned data: {len(df)} rows")

# Save cleaned data
df.to_csv('cleaned_sales_data.csv', index=False)
print("✅ Cleaned data saved as 'cleaned_sales_data.csv'")
# Show summary statistics
print("\nSummary Statistics:")
print(f"Total Revenue: NPR {df['Price'].sum():,.2f}")
print(f"Total Orders: {len(df)}")
print(f"Average Order Value: NPR {df['Price'].mean():,.2f}")
