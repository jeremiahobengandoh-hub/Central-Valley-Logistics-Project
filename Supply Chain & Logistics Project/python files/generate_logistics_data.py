import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Set random seed for consistency
np.random.seed(42)
num_records = 15000

print("Generating raw Central Valley logistics data...")

# 1. Generate Warehouses (Local Hubs)
warehouses = [
    {"warehouse_id": "WH-01", "location": "Manteca, CA", "capacity_sqft": 500000},
    {"warehouse_id": "WH-02", "location": "Tracy, CA", "capacity_sqft": 750000},
    {"warehouse_id": "WH-03", "location": "Stockton, CA", "capacity_sqft": 1000000}
]
df_warehouses = pd.DataFrame(warehouses)

# 2. Generate Products
products = [
    {"product_id": f"PROD-{i:03d}", "category": cat, "unit_weight_lbs": round(np.random.uniform(1.5, 45.0), 2)}
    for i, cat in enumerate(["Electronics", "Apparel", "Home Goods", "Automotive", "Industrial"] * 4, 1)
]
df_products = pd.DataFrame(products)

# 3. Generate Carriers
carriers = [
    {"carrier_id": "CR-01", "carrier_name": "Valley Freight Express", "base_rate_per_mile": 2.50},
    {"carrier_id": "CR-02", "carrier_name": "Pacific Dispatch", "base_rate_per_mile": 2.10},
    {"carrier_id": "CR-03", "carrier_name": "Golden State Logistics", "base_rate_per_mile": 2.85}
]
df_carriers = pd.DataFrame(carriers)

# 4. Generate Core Shipments (Fact Data)
start_date = datetime(2025, 1, 1)
shipment_data = []

for i in range(10001, 10001 + num_records):
    wh = np.random.choice(warehouses)
    prod = np.random.choice(products)
    carrier = np.random.choice(carriers)
    
    order_dt = start_date + timedelta(days=int(np.random.uniform(0, 365)), hours=int(np.random.uniform(0, 23)))
    
    # Simulate realistic operational delays (processing time)
    ship_delay = int(np.random.choice([1, 2, 3, 4], p=[0.6, 0.25, 0.1, 0.05]))
    ship_dt = order_dt + timedelta(days=ship_delay)
    
    # Simulate transit delays (delivery time based on distance)
    distance = int(np.random.uniform(15, 450))
    random_delay = int(np.random.choice([0, 1, 2], p=[0.7, 0.2, 0.1]))
    delivery_delay = max(1, int(distance / 150) + random_delay)
    delivery_dt = ship_dt + timedelta(days=delivery_delay)
        
    quantity = int(np.random.negative_binomial(10, 0.3) + 1)
    
    shipment_data.append({
        "shipment_id": f"SHP-{i}",
        "order_date": order_dt.strftime("%Y-%m-%d %H:%M:%S"),
        "ship_date": ship_dt.strftime("%Y-%m-%d %H:%M:%S"),
        "delivery_date": delivery_dt.strftime("%Y-%m-%d %H:%M:%S") if delivery_dt else None,
        "warehouse_id": wh["warehouse_id"],
        "product_id": prod["product_id"],
        "carrier_id": carrier["carrier_id"],
        "distance_miles": distance,
        "quantity_shipped": quantity
    })

df_shipments = pd.DataFrame(shipment_data)

# Export to raw CSV files
df_warehouses.to_csv("raw_warehouses.csv", index=False)
df_products.to_csv("raw_products.csv", index=False)
df_carriers.to_csv("raw_carriers.csv", index=False)
df_shipments.to_csv("raw_shipments.csv", index=False)

print("Success! 4 raw CSV files have been created in your workspace directory.")
