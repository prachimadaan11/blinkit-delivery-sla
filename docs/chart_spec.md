# Chart Specification

## Chart 1: Where does the promise break?
- **Type:** heatmap (6 areas by 4 time bands). Rule: comparison across two categories.
- **Axes:** time band (horizontal), area (vertical). Cell value: on-time rate in %.
- **Baseline:** there are no bar lengths. The colour scale runs from 0 to 100% so that differences are not exaggerated.
- **Colour:** one blue hue, darker for a lower on-time rate. No rainbow. Each cell also shows its number.

| Area | Morning | Lunch | Afternoon | Evening |
|---|---|---|---|---|
| Andheri | 91.9192 | 92.0424 | 91.7981 | 8.2627 |
| Koramangala | 92.4290 | 90.9320 | 92.6056 | 30.5785 |
| Whitefield | 91.4956 | 51.4986 | 91.0828 | 75.5294 |
| Powai | 92.0635 | 90.4762 | 90.2878 | 70.1717 |
| HSR Layout | 89.5425 | 91.4439 | 91.8239 | 72.0524 |
| Thane | 89.9408 | 90.2375 | 91.7857 | 73.0088 |

## Chart 2: Which time of day is worst?
- **Type:** vertical bar chart. Rule: comparison.
- **Axes:** time band (horizontal), on-time rate in % (vertical).
- **Baseline:** zero, because a cut axis would exaggerate the gaps (lie factor above 1).
- **Colour:** orange for Evening, grey for the other bands. This stays readable for colour-blind readers.

| Band | Orders | On-time % |
|---|---|---|
| Morning | 1914 | 91.2226 |
| Lunch | 2272 | 84.6391 |
| Afternoon | 1791 | 91.5690 |
| Evening | 2757 | 54.2256 |

## Chart 3: Which fix saves the most time?
- **Type:** horizontal bar chart. Rule: comparison.
- **Axes:** estimated minutes saved over four weeks (horizontal), fix (vertical).
- **Baseline:** zero, so bar lengths are honest.
- **Colour:** one blue hue for all bars. Labels show the recommended order.

| Recommended order | Fix | Minutes saved |
|---|---|---|
| 1 | Evening rider capacity | 7017.7456 |
| 2 | Shorter radius by 0.5 km | 9028.5037 |
| 3 | Fruits and vegetables picking | 2960.5123 |

## Dashboard
The three charts sit in a tiled layout, with Chart 1 across the top and Charts 2 and 3 below it. Clicking an area or time band in Chart 1 filters Chart 2. Chart 3 is not filtered, because the savings were estimated for all orders together. The reader gets one city filter (Mumbai or Bengaluru) that applies to Chart 1; Charts 2 and 3 are labelled as covering both cities.
