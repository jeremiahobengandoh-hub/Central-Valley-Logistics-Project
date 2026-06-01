# Central Valley Logistics & Supply Chain Performance Analysis

## Project Overview
This project simulates an end-to-end business intelligence and data engineering lifecycle for a regional distribution network across major freight hubs in the California Central Valley (Manteca, Tracy, and Stockton). By constructing a relational star schema from raw operational data, cleaning the datasets, and executing advanced SQL analysis, this project uncovers actionable insights regarding shipping volumes, carrier efficiency, and freight distribution patterns across Northern California's primary supply chain corridor.

### 🔗 Live Interactive Dashboard
[**View the Interactive Tableau Executive Dashboard**](https://public.tableau.com/views/CentralValleySupplyChainLogisticsDashboard/Dashboard1?:language=en-GB&publish=yes&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link)

---

## Technical Architecture & Pipeline
1. **Data Engineering & Cleaning:** Processed raw source files using **Python (Pandas)** to handle data types, clean string formatting (resolving geographic entity variations), and ensure referential integrity.
2. **Relational Database Modeling:** Designed and implemented a optimized **Star Schema** in **PostgreSQL**.
   * **Fact Table:** `clean_shipments` (contains core transactional metrics: `Quantity Shipped`, `Distance Miles`, dates).
   * **Dimension Tables:** `clean_warehouses` (Hub Locations), `clean_carriers` (Vendor attributes), and `clean_products` (Inventory attributes).
3. **Advanced Analytics:** Leveraged PostgreSQL window functions, relational joins, and aggregations to analyze vendor performance and volume trends.
4. **Business Intelligence:** Connected the data warehouse to **Tableau** to build an interactive, executive-facing dashboard mapping freight metrics dynamically.

---

## Database Schema (Star Schema)
