# Blinkit Delivery SLA Diagnostic

Where the 10-minute delivery promise breaks in Mumbai and Bengaluru, why, and which three fixes to make first. The data is synthetic and does not reflect Blinkit's real records.

## Headline results
- On-time rate (10 minutes or less): 77.9025%
- Worst cells: Andheri evening (8.2627%), Koramangala evening (30.5785%), Whitefield lunch (51.4986%)
- Recommended order: evening rider capacity, shorter delivery radius, faster fruit and vegetable picking

## Run order
Run from the repository root:

```
pip install -r requirements.txt
python generate_data.py
python code/part_a.py
python code/part_b.py
python code/part_c.py
```

## Data fingerprint
```
orders_raw.csv rows = 9060
sum of items = 37016
sum of store_id = 59229
```

## Why each cleaning rule is reasonable
1. **Duplicates are dropped** because a repeated row would count the same order twice.
2. **Defects are counted first** so that every later change can be traced.
3. **Area and category text is standardised** so that one area or category is not split by spelling.
4. **Impossible values are replaced with the median of valid values** because the rest of the order is still usable and the median is not pulled by extreme numbers. The medians were computed before any value was replaced.
5. **Blank delivery times are dropped** because filling them would invent whether the order was late.
6. **New columns are derived** so that time band, on-time status and flags are defined the same way in every Part.

## Where to find the written work
- `docs/`: KPI tree, data dictionary, findings, chart specification, executive memo
- `agent/`: assistant specification, grounding pack, two runs, verification log
- `outputs/`: every number produced by the code

## AI assistance
Used AI for code suggestions, syntax corrections and improving technical documentations.
Used AI to identify errors, troubleshoot issues and understand unexpected outputs.
Used AI to better understand the functionality of 'helpers.py' and how to incorporate its functions into the project implementation.