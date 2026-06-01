import pandas as pd
import numpy as np

print("Starting ETL & Data Cleaning Process...")

# 1. Load the raw data
df_shipments = pd.read_csv("raw_shipments.csv")
df_warehouses = pd.read_csv("raw_warehouses.csv")
df_products = pd.read_csv("raw_products.csv")
df_carriers = pd.read_csv("raw_carriers.csv")

# 2. Inspect Missing Data
missing_deliveries = df_shipments["delivery_date"].isna().sum()
print(f"Found {missing_deliveries} shipments missing a delivery_date.")

# 3. Clean Missing Data (Imputation)
# If delivery_date is missing, we calculate a realistic one: ship_date + estimated transit days
df_shipments["ship_date"] = pd.to_datetime(df_shipments["ship_date"])

# Create a fallback delivery date calculation
estimated_transit_days = np.maximum(1, (df_shipments["distance_miles"] / 150).astype(int) + 1)
fallback_delivery = df_shipments["ship_date"] + pd.to_timedelta(estimated_transit_days, unit='D')

# Fill in the missing delivery dates
df_shipments["delivery_date"] = pd.to_datetime(df_shipments["delivery_date"])
df_shipments["delivery_date"] = df_shipments["delivery_date"].fillna(fallback_delivery)

# Double check that there are no more missing values
print(f"Missing delivery dates after cleaning: {df_shipments['delivery_date'].isna().sum()}")

# 4. Save the polished, clean datasets
df_warehouses.to_csv("clean_warehouses.csv", index=False)
df_products.to_csv("clean_products.csv", index=False)
df_carriers.to_csv("clean_carriers.csv", index=False)
df_shipments.to_csv("clean_shipments.csv", index=False)

print("ETL complete! 4 clean CSV files are ready for PostgreSQL.")
