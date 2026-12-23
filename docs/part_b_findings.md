# Part B Findings

## (a) The three bottlenecks
1. Andheri | Evening: 8.2627% on time
2. Koramangala | Evening: 30.5785% on time
3. Whitefield | Lunch: 51.4986% on time

The fourth-lowest cell, Powai | Evening, is at 70.1717%. That is 70.1717 - 51.4986 = 18.6731 percentage points above the third.

## (b) Lowest band, category and cluster
- Band: Evening, 54.2256%
- Category: Fruits & Vegetables, 62.8239%
- Cluster: Andheri, 64.9351%

A cluster average hides time patterns. Whitefield is 76.5722% on time overall, but only 51.4986% at lunch.

## (c) Boundary note
On time is 77.9025% using delivery_min <= 10, and 65.0905% using < 10. The gap is 77.9025 - 65.0905 = 12.8120 percentage points, so the rule must be written down. This analysis uses <= 10.

## (d) Test 1: bottlenecks against all other orders
- H0: mean delivery time of other orders >= mean of bottleneck orders
- H1: mean delivery time of other orders < mean of bottleneck orders
- Alpha: 0.05
- Means: 8.1374 min (others) and 12.0907 min (bottlenecks)
- p-value: 0.0000 at four decimals
- Decision: reject H0

A Type I error would mean spending money on fixing these three cells when they are not really slower. The p-value overstates the evidence because the cells were chosen for looking worst before being tested.

## (e) Test 2: Thane against Powai
- H0: Thane mean >= Powai mean
- H1: Thane mean < Powai mean
- Alpha: 0.05
- Means: 8.2602 min and 8.3104 min
- p-value: 0.2697
- Decision: fail to reject H0

This does not prove the two areas are equal. It only means this data shows no clear evidence that Thane is faster. A Type II error would mean Thane really is faster and we missed it, so we would miss a chance to improve Powai.

## (f) Where is not why
The cells show where the promise breaks, not why it breaks. This is correlation, not causation. One possible lurking variable is road traffic at those hours, which is not in the data.