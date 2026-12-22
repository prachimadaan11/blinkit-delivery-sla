# KPI Tree: Blinkit 10-Minute Delivery

## North Star
**On-time delivery rate (`on_time_pct`): 77.9025%**
Formula: mean(on_time) x 100, where on time means delivery_min <= 10.
Owner: Regional Operations Director

## Influencing metrics

| Metric | Formula | Value | How it moves the North Star | Owner |
|---|---|---|---|---|
| Evening-peak order share | evening_peak_orders / rows_clean = 2757 / 8734 | 31.5663% | More orders in the busy evening can create queues and lower on-time %. | Rider Fleet Manager |
| Fruits and vegetables order share | fruits_veg_orders / rows_clean = 1891 / 8734 | 21.6510% | These orders may take longer to pick, which would lower on-time %. | Dark Store Picking Lead |
| Mean delivery time | mean_delivery_min | 8.7362 min | Shorter deliveries move more orders within 10 minutes. | Last-Mile Operations Manager |
| Daily order volume | rows_clean / distinct_order_dates = 8734 / 28 | 311.9286 orders per day | More orders per day can stretch pickers and riders. | Capacity Planning Lead |

## Guardrails

| Metric | Formula | Value | How pushing the North Star could damage it | Owner |
|---|---|---|---|---|
| Strict on-time rate | on_time_pct_strict | 65.0905% | Teams could aim to land at exactly 10 minutes, so this stays flat or falls. | Service Quality Lead |
| Median delivery time | median_delivery_min | 9.0000 min | Rescuing only the slowest orders could let the typical order get slower. | Store Operations Manager |
| Blank delivery time share | blank_delivery_min / rows_after_dedupe = 266 / 9000 | 2.9556% | Late orders could go unrecorded to make the rate look better. | Data Quality Analyst |
Not measured in this data: rider safety. Faster targets should not be met by riders speeding, so it should be tracked separately.

## Type of analysis
This tree is **descriptive**. It describes what happened. Part C adds a regression to estimate what drives delivery time and what fixes will save the most minutes, moving toward predictive and prescriptive decisions.