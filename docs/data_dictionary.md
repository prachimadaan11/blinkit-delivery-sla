# Data Dictionary

| Table | Column | Meaning | Unit or allowed values | Owning team | Data-quality risk |
|---|---|---|---|---|---|
| orders_raw | order_id | Order number | Whole number | Order Platform | Duplicate rows: 60 removed. |
| orders_raw | store_id | Dark store that served the order | 1 to 12 | Store Operations | Grouping by cluster can hide a difference between two stores in it. |
| orders_raw | cluster | Dark store area | Andheri, Powai, Thane, Koramangala, Whitefield, HSR Layout | Store Operations | Inconsistent spelling: 17 spellings for 6 areas. |
| orders_raw | city | City of the order | Mumbai, Bengaluru | Regional Operations | A city average can hide a failing area or time band. |
| orders_raw | category | Product category | Dairy & Bread, Fruits & Vegetables, Snacks & Beverages, Personal Care, Household | Category Management | Inconsistent spelling: 10 spellings for 5 categories. |
| orders_raw | order_ts | When the order was placed | YYYY-MM-DD HH:MM:SS | Order Platform | No time zone is recorded, so the hour is read as local time. |
| orders_raw | items | Number of items in the order | Whole number | Category Management | It does not show item size or how hard an item is to pick. |
| orders_raw | distance_km | Store to customer distance | Kilometres | Last-Mile Operations | Impossible values: 42 above 10 km, replaced with the median 1.8. |
| orders_raw | riders_per_open_order | Riders online per open order | Ratio | Rider Fleet | It moves with demand, so it may repeat what the evening flag already shows. |
| orders_raw | delivery_min | Minutes from order to delivery | Minutes | Last-Mile Operations | Blank values: 266 rows dropped. Impossible values: 23 above 90, replaced with the median 9. |