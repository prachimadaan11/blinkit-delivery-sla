# Part C Findings

## (a) Recommended fixes, in priority order
1. **Add evening rider capacity** (estimated 7017.7456 minutes saved). It targets the two worst cells, Andheri | Evening and Koramangala | Evening.
2. **Shorten the delivery radius by 0.5 km** (estimated 9028.5037 minutes saved). It helps orders in every area and time.
3. **Speed up fruits and vegetables picking** (estimated 2960.5123 minutes saved). It targets the lowest category, 62.8239% on time.

By minutes saved alone, the shorter radius ranks first. I recommend evening capacity first because it acts directly on the two worst bottlenecks, while the radius saving is spread across all orders. None of these fixes directly targets Whitefield | Lunch. The savings are estimates over the four weeks.

## (b) Full model and final model
In the full model, riders_per_open_order has a coefficient of 0.2662, which suggests more riders mean slower delivery. This does not make sense. It has a correlation of -0.9607 with evening_peak, so the two carry nearly the same information. Dropping it barely changes R squared (0.6792 to 0.6790).

## (c) Flagged cluster
Andheri has a mean residual of 0.9345 minutes, above the 0.5 limit. Its orders are slower than the model predicts, and the cause is unknown. The model's R squared is 0.6790, so about 1 - 0.6790 = 0.3210 of the variation is not explained.

## (d) A/B test for the first fix
- **What is randomised:** each store-evening at the Andheri and Koramangala stores
- **Treatment group:** store-evenings with extra riders
- **Control group:** store-evenings with normal staffing
- **Metric:** on-time rate of evening orders
- **H0:** the treatment on-time rate is less than or equal to the control rate
- **H1:** the treatment on-time rate is higher than the control rate
- **Alpha:** 0.05

Caveat: the regression shows that evening orders are slower, not that a lack of riders causes it. The test is needed to check this.