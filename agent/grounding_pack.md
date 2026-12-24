# Grounding Pack

## Facts
| # | Fact | Value | Source file |
|---|---|---|---|
| 1 | Clean orders | 8734 | outputs/part_a_results.txt |
| 2 | Overall on-time rate (10 minutes or less) | 77.9025% | outputs/part_a_results.txt |
| 3 | Worst cell: Andheri, Evening | 8.2627% on time | outputs/part_b_results.txt |
| 4 | Second worst: Koramangala, Evening | 30.5785% on time | outputs/part_b_results.txt |
| 5 | Third worst: Whitefield, Lunch | 51.4986% on time | outputs/part_b_results.txt |
| 6 | Worst three cells against other orders | 12.0907 against 8.1374 minutes, significant | outputs/part_b_results.txt |
| 7 | Thane against Powai | p = 0.2697, no clear difference | outputs/part_b_results.txt |
| 8 | Extra time for an evening order | 2.5454 minutes | outputs/part_c_results.txt |
| 9 | Shorter radius saving | 9028.5037 minutes | outputs/part_c_results.txt |
| 10 | Evening capacity saving | 7017.7456 minutes | outputs/part_c_results.txt |
| 11 | Fruits and vegetables picking saving | 2960.5123 minutes | outputs/part_c_results.txt |
| 12 | Model R squared | 0.6790 | outputs/part_c_results.txt |
| 13 | Andheri delay not explained by the model | 0.9345 minutes | outputs/part_c_results.txt |

## Decision guidelines
1. Rank problems by area and time cell, not by the overall average.
2. Call a difference real only when p is below 0.05.
3. Never recommend a fix on minutes saved alone. Check which bottleneck it targets.
4. Recommended order: evening rider capacity, then shorter radius, then fruits and vegetables picking.
5. Test a fix with an A/B experiment before rolling it out everywhere.