\# Supply Chain Delay Analysis



\## Problem

Which e-commerce orders are delivered late, and what is linked to the delays?



\## Data

E-Commerce Delivery Analytics Dataset (Kaggle, by datascikhan): 50,000 orders, 30 columns.

Note: the data appears to be simulated, not real company records.

Source: https://www.kaggle.com/datasets/datascikhan/e-commerce-delivery-and-shipping-data-2026



\## Tools

Python (pandas), Power BI



\## Steps

1\. Checked for blank values and duplicates (none found)

2\. Verified the delay column (early deliveries count as 0)

3\. Analyzed late % by shipping method, carrier, weather and warehouse city

4\. Built a Power BI dashboard



\## Findings

\- 56.32% of orders were late

\- Weather: Snow 93.5% late, Clear 35.0%

\- Shipping method: International 67.7%, Same Day 24.5%

\- Carrier: GlobalExpress 65.8%, SwiftShip 47.3%

\- Warehouse city made little difference (54.3% to 57.6%)



\## Recommendations

\- Allow extra delivery days during snow and storms

\- Review delivery promises for International and Economy shipping

\- Compare carriers within the same shipping method and weather before changing them



\## Dashboard

!\[Dashboard](dashboard.png)

