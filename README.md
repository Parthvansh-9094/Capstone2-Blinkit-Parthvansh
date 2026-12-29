# Capstone2-Blinkit-Parthvansh
[README.md](https://github.com/user-attachments/files/36977230/README.md)

# Blinkit Delivery SLA Diagnostic

## A1. Data cleaning
```
                step  rows
            raw rows 20702
  duplicates removed   240
test records removed    30
          clean rows 20432
           cancelled   660
           delivered 19772
```
- Removed duplicates: if skipped, some orders would be counted twice and distort compliance.
- Removed test records: if skipped, 30 fake fast orders would make compliance look better.
- Fix city names: if skipped, one city would be split into several.
- Added cluster: if skipped, late orders could not be traced to an area.

## A2. KPI card
| Field | Value |
|---|---|
| Name | SLA Compliance |
| Definition | Share of delivered orders that arrived within 10 minutes |
| Question Answered | How often is the 10-minute promise kept? |
| Formula | on-time delivered orders / delivered orders |
| Counted On | Delivered orders (cancelled excluded) |
| Cut By | City, week, day-part, cluster, category |
| Target | 90% in every city |
| Starting Point | 84.26% (2 to 29 November 2026) |
| Owner | Regional operations director |
| Source | orders_clean.csv |

With <= 10 compliance is 84.26%; with < 10 it is 83.38%. 173 orders took exactly 10.0 minutes. I publish 84.26% because the promise counts 10 minutes as on time.

## A3. Baseline
```
--- Overall ---
   on_time
0    84.26

--- By City ---
        city  on_time
0  Bengaluru    84.92
1     Mumbai    83.60

--- Weekly Trend ---
  week  on_time
0   44    86.51
1   45    85.52
2   46    83.73
3   47    81.26
```
SQL and pandas agree on the overall and city figures. Weeks 44 to 47 are weeks 1 to 4.

## A4. Stakeholders
| Quadrant | Roles | Action |
|---|---|---|
| High influence, high interest | Regional operations director, City operations heads | Weekly Monday review |
| High influence, low interest | Finance | Finance — Cost-impact sign-off |
| High Practical influence, high interest | Dark-store managers | Two-way feedback |
| Working partner for logs & dashboard | Data partners | Keep informed |

| Ask | Need | Build |
|---|---|---|
| Pinpoint which city clusters and evening peak windows drive 10-minute SLA misses | Separate store delays from transit delays to prioritize the top 3–5 problem clusters | Root-cause breakdown (pick vs. dispatch vs. transit lag) and a weekly cluster tracker |

The regional operations director needs to review late-delivery patterns weekly so that fixes reach the worst areas first.

## B1. Time of day
```
day_part  orders  late  on_time
  1. Morning    3509   274    92.19
   2. Midday    3253   240    92.62
3. Afternoon    3739   268    92.83
  4. Evening    7387  2197    70.26
    5. Night    1884   134    92.89
```
The majority of late deliveries happen in the evening, where on-time compliance drops to 70.26%. All other times it is nearly 92%, which meets the 90% target.

## B2. Clusters
```
        city       cluster  orders  late  on_time
0  Bengaluru    Whitefield    2478   633    74.46
1  Bengaluru   Koramangala    2473   289    88.31
2  Bengaluru   Indiranagar    2399   276    88.50
3  Bengaluru    HSR Layout    2475   284    88.53
4     Mumbai   Lower Parel    2534   420    83.43
5     Mumbai  Andheri West    2466   404    83.62
6     Mumbai         Powai    2460   402    83.66
7     Mumbai        Bandra    2487   405    83.72
```
Whitefield is clearly the weakest area, with only 74.46% on time. In Mumbai the four areas are almost the same, so their ranks do not mean much.

## B3. Categories
```

category
Fruits & Vegetables          80.07
Ice Cream & Frozen           83.07
Personal Care & Household    84.82
Grocery & Staples            85.56
Dairy & Bakery               85.95
Snacks & Beverages           86.06
city                       Bengaluru  Mumbai
category                                    
Dairy & Bakery                 84.49   87.41
Fruits & Vegetables            85.99   74.34
Grocery & Staples              85.06   86.06
Ice Cream & Frozen             81.89   84.23
Personal Care & Household      84.94   84.69
Snacks & Beverages             85.96   86.17
time                       Evening  Other
category                                 
Dairy & Bakery               73.25  93.49
Fruits & Vegetables          61.35  88.77
Grocery & Staples            71.68  93.58
Ice Cream & Frozen           72.34  93.67
Personal Care & Household    70.56  93.49
Snacks & Beverages           72.10  93.96
```
Fruits and vegetables are a weak point, mainly in Mumbai, in the evening and at other times. Ice cream only looks weak because many of its orders come in the evening.

## B4. Top 3 bottlenecks
```

size   sum  excess_late  on_time
day_part                                  
Evening   7387  2197      1033.95    70.26
            size  sum  excess_late  on_time
cluster                                    
Whitefield  2478  633       242.85    74.46
                            size  sum  excess_late  on_time
city   category                                            
Mumbai Fruits & Vegetables  1968  505       195.15    74.34
```

1. Evening: many orders come together and rush-traffic of office-commuters, so deliveries get late. (Hypothesis)
2. Whitefield: customers may live far from the store (1.65 km). (Hypothesis)
3. Fruits and vegetables in Mumbai: Fresh fruits and vegetables are sold out in the morning and weighing them takes time. (Hypothesis)

## B5. Evidence check
```

Evening vs other day-parts: gap 2.08, 95% CI 2.00 to 2.15
Whitefield vs other clusters: gap 1.34, 95% CI 1.23 to 1.45
Mumbai F&V vs other Mumbai: gap 1.33, 95% CI 1.20 to 1.45
Ice Cream vs Grocery, all hours: gap 0.23, 95% CI 0.10 to 0.36
Ice Cream vs Grocery, outside Evening: gap -0.11, 95% CI -0.25 to 0.02
```
The three main bottlenecks are genuine patterns rather than random noise, as every one of their estimated ranges sits cleanly above zero. Ice cream isn't a problem on its own—outside of evening hours, any gap in delivery time essentially vanishes.

## C. Dashboard
See dashboard_spec.md.

## D1. First-read prompt
Task: Give a first read of orders_raw.csv.
Context: Columns: order_id, customer_id, store_id, city, category (text); order_ts (datetime); items, order_value_inr (integers); distance_km, delivery_minutes (decimals); status (delivered or cancelled). Cancelled orders have blank delivery_minutes. A delivered order is on time if delivery_minutes <= 10.
Constraints: Use only these columns. Compute everything with code. List assumptions instead of guessing. Say when a number cannot be computed.
Format: Give rows, columns and date range; a column profile; quality issues; three headline numbers with the code used; questions for the data owner.

## D2. Audit of the draft
Setup for the proofs:
```
import pandas as pd
raw = pd.read_csv("orders_raw.csv")
d = pd.read_csv("orders_clean.csv")
x = d[d["status"] == "delivered"]
```
| No. | Claim | Correct statement | Proof | Error type |
|---|---|---|---|---|
| 1 | "The file holds 20,702 orders from 2 to 29 November 2026." | 20,702 raw rows, but 20,432 orders after removing 240 duplicates and 30 test records | `len(raw), len(d)` | Rows counted as orders |
| 2 | "Mumbai delivered 3,380 orders." | Mumbai delivered 9,947 orders | `len(x[x.city == "Mumbai"])` | Wrong count |
| 3 | "Average customer satisfaction is 4.2 out of 5 across all clusters." | There is no rating available or given; no rating column | `d.columns.tolist()` | Made-up number |
| 4 | "The average delivery takes 7.7 minutes, so the 10-minute promise is met for almost every order." | Average is 7.7, but 3,113 orders (15.74%) were late | `x.delivery_minutes.mean(), (x.delivery_minutes > 10).sum()` | Wrong conclusion from an average |
| 5 | "The fastest delivery took 1.0 minute, a new record." | 2.6 minutes; 1.0 is from test records | `raw.delivery_minutes.min(), x.delivery_minutes.min()` | Test data included |
| 6 | "Compliance fell from 86.5% in week 1 to 81.3% in week 4, a 12-point drop." | 86.51% to 81.26%, a 5.25-point drop and not 12-point drop | `round(86.51 - 81.26, 2)` (weekly figures in A3) | Wrong calculation |
| 7 | "Late deliveries are caused by a shortage of riders." | No data is provided regarding the case of riders shortage; no rider data | `d.columns.tolist()` | Unsupported cause |
| 8 | "Delays are skyrocketing everywhere, so the worst cluster should be closed." | A 5.25-point fall; Whitefield is 74.46% on time and closing it is not supported | `((x.delivery_minutes <= 10).groupby(x.cluster).mean() * 100).round(2)` | Exaggeration and unsupported action |

## D3. Reusable pipeline
```
Raw rows: 20702
Duplicates removed: 240
Test records removed: 30
Clean rows: 20432
Cancelled: 660
Delivered: 19772
Overall compliance: 84.26
Bengaluru compliance: 84.92
Mumbai compliance: 83.6
Worst cluster: Whitefield 74.46
```

## E1. Decision memo

**To:** Regional Operations Director

### Decision Required
Approve action on three late-delivery patterns, starting with the evening.

### What We Found
From 2 to 29 November 2026, 84.26% of delivered orders were on time (10 minutes or less), against the 90% target. Weekly compliance fell from 86.51% in week 1 to 81.26% in week 4. The evening (7 to 9 pm) is the largest problem. Ice Cream & Frozen looks weak, but it is not a bottleneck by itself: outside the evening it performs like Grocery & Staples. The exact root causes cannot be confirmed from order logs alone, as the dataset lacks rider, weather, and store-staffing records.

### Evidence
| Pattern | Orders | On time | Benchmark | Excess late orders |
|---|---|---|---|---|
| Evening | 7,387 | 70.26% | 90% target; overall 84.26% | 1,034 |
| Whitefield | 2,478 | 74.46% | 90% target; overall 84.26% | 243 |
| Mumbai Fruits & Vegetables | 1,968 | 74.34% | 90% target; overall 84.26% | 195 |

### Recommendation
1. **Trial** extra packing staff and delivery partners from 7 to 9 pm. Owner: city operations heads. Due: 15 January 2027.
2. **Review** delivery distances and store coverage in Whitefield. Owner: Bengaluru operations head. Due: 22 January 2027.
3. **Time** the picking and packing of fruits and vegetables in Mumbai. Owner: Mumbai dark-store managers. Due: 22 January 2027.

### Next Steps
Track evening compliance daily against the 90% target. Collect rider, staffing, weather and stock data. Review the trial results after two weeks and expand only what improves compliance.

### Limitations
The data is synthetic and covers only four weeks. The patterns overlap, so their excess late orders should not be added together. They show where delays occur, not why. Each cause is a hypothesis to test.

## E2. For dark-store managers
**84% compliance:** Right now, roughly 84 out of every 100 delivered orders arrive within the 10-minute promise, while 16 miss the mark. Getting to our 90% SLA target means cutting those late orders down from 16 per 100 to fewer than 10.

**Why is an average under 8 minutes not enough?** The promise is for each customer, not for the average. Many fast orders can hide the slow ones. More than 3,000 orders were still late.

**What is a 95% interval?** It is a likely range for a difference. Evening deliveries take about 2 minutes longer, with a range of 2.00 to 2.15 minutes. The range is far from zero, so the delay is very unlikely to be just luck. It does not tell us why it happens.

## E3. Extension X1: distance
```

distance  orders  all_areas  orders_without_whitefield  without_whitefield
 1. under 1.0 km   10339      91.04                      10023               91.08
2. 1.0 to 1.5 km    5545      82.02                       4822               81.56
  3. over 1.5 km    3888      69.39                       2449               71.54
```
Distance is a bottleneck in its own right. Compliance falls from 91.04% under 1 km to 69.39% over 1.5 km. Without Whitefield it still falls from 91.08% to 71.54%.

## E4. AI-use log
See docs/AI_LOG.md.
