# Dashboard specification

## C1. Worksheets
| Sheet | Question answered | Chart type | Columns | Rows | Marks (colour) | Filters | Values shown |
|---|---|---|---|---|---|---|---|
| 1 | Are we meeting 90%? | Big number | none | none | Red below 90% | City | 84.26% |
| 2 | Is it getting worse? | Line | Week | Compliance | One colour | City | Weeks 1-4: 86.51, 85.52, 83.73, 81.26% |
| 3 | When are we late? | Bar | Day-part | Compliance | Red below 90% | City | Morning 92.19, Midday 92.62, Afternoon 92.83, Evening 70.26, Night 92.89% |
| 4 | Where are we late? | Horizontal bar | Compliance | Cluster | Green at or above 90%, red below | City, Top-N | Whitefield 74.46% (excess 243); Lower Parel 83.43% (excess 21); Andheri West 83.62% (excess 16); Powai 83.66% (excess 15); Bandra 83.72% (excess 13); Koramangala 88.31% (excess -100); Indiranagar 88.50% (excess -102); HSR Layout 88.53% (excess -106) |
| 5 | What is late? | Horizontal bar | Compliance | Category | Red below 90% | City | Fruits & Vegetables 80.07%; Ice Cream & Frozen 83.07%; Personal Care & Household 84.82%; Grocery & Staples 85.56%; Dairy & Bakery 85.95%; Snacks & Beverages 86.06% |

## C2. Interactivity
- City filter: applied to all five worksheets.
- Top-N parameter: integer, current value 5, range 3 to 8. Limits sheet 4 to the top N clusters by excess late orders.
- Mark annotation (Evening bar): "Evening: only 70.26% on time"
- Point annotation (week 4): "Week 4 fell to 81.26%"
- Area annotation (weeks 1 to 4): "Below the 90% target in all four weeks"

## C3. Layout and refresh
Canvas 1200 x 768, placed in this order:
1. Title and City filter: sets what the viewer is looking at.
2. Big number: shows first whether the target is met.
3. Weekly trend: shows whether it is getting worse.
4. Day-part chart: shows the biggest problem.
5. Cluster chart with Top-N: shows where to act.
6. Category chart: gives supporting detail.

Refresh: once a day. The review does not need live data, and real-time refresh would add computing and maintenance cost.
