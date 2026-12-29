# Data Dictionary — Blinkit Delivery SLA

The raw input table for the fields below is `orders_raw.csv`. The table column is included to make the source of each field explicit.

| Table | Column | Meaning | Unit / Allowed Values | Owner | Data-quality risk |
|---|---|---|---|---|---|
| orders_raw | order_id | Unique identifier for each order | Unique order ID | Data Engineering | 60 exact duplicate rows were identified and removed. Duplicate records can inflate order counts and KPIs. |
| orders_raw | store_id | Identifier of the store fulfilling the order | Numeric store ID | Store Operations | Incorrect or unmapped store IDs can assign orders to the wrong store. |
| orders_raw | cluster | Operational delivery cluster associated with the order | Andheri, Powai, Thane, Koramangala, Whitefield, HSR Layout | City Operations | 17 distinct raw spellings were standardised into 6 clusters. Inconsistent spelling can split the same cluster into multiple groups. |
| orders_raw | city | City where the order was placed | Mumbai or Bengaluru | City Operations | Incorrect city assignment or inconsistent naming can distort city-level comparisons. |
| orders_raw | category | Product category of the order | Dairy & Bread, Fruits & Vegetables, Snacks & Beverages, Personal Care, Household | Category Operations | 10 distinct raw spellings were standardised into 5 categories. Inconsistent naming can distort category-level analysis. |
| orders_raw | order_ts | Timestamp when the order was placed | Date and time | Order Management / Data Engineering | Invalid timestamps or timezone inconsistencies can place orders in the wrong date or time band. |
| orders_raw | items | Number of items in the order | Positive integer count | Store Operations | Zero, negative or incorrectly recorded item counts can distort workload analysis. |
| orders_raw | distance_km | Delivery distance from store to customer | Kilometres; positive numeric value | Logistics / Routing | 42 impossible values above 10 km were replaced with the valid median of 1.8 km. GPS or routing errors can distort distance analysis. |
| orders_raw | riders_per_open_order | Available riders divided by open orders | Numeric ratio | City Operations | Stale rider or open-order counts can make this ratio misleading, particularly when order volume changes quickly. |
| orders_raw | delivery_min | Total delivery duration | Minutes; positive numeric value | Delivery Operations | 266 blank values were identified and excluded. 23 impossible values above 90 minutes were replaced with the valid median of 9 minutes. |

## Data-quality treatment

- Exact duplicate records were removed before further checks.
- Impossible delivery and distance values were replaced using their respective valid medians calculated after deduplication.
- Orders with blank delivery time were excluded from the cleaned analysis dataset.
- Cluster and category names were standardised before aggregation.
- These results are based on a synthetic dataset created for this capstone, not actual Blinkit operational records.
