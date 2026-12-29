
# Part B: Diagnostic Findings — Where the 10-Minute Promise Breaks

## 1. Executive Summary

The cleaned dataset contains 8,734 orders. Delivery performance is uneven across clusters, time bands and product categories.

The most serious issue is concentrated in specific cluster-time combinations rather than being uniformly distributed across both cities.

The three weakest combinations are:

| Cluster | Time band | Orders | On-time rate |
|---|---|---:|---:|
| Andheri | Evening | 472 | 8.26% |
| Koramangala | Evening | 484 | 30.58% |
| Whitefield | Lunch | 367 | 51.50% |

Together, these combinations contain 1,323 orders, approximately 15.15% of all cleaned orders.

The fourth-lowest combination is Powai Evening, with an on-time rate of 70.17%.

## 2. SLA Definition: Standard vs Strict

The project uses two related definitions, which must not be confused:

- **Standard on-time SLA:** delivery time **less than or equal to 10 minutes** (`delivery_min <= 10`). An order delivered in exactly 10 minutes is counted as on time. The cleaned dataset's standard on-time rate is **77.9025%**.
- **Strict on-time measure:** delivery time **less than 10 minutes** (`delivery_min < 10`). An order delivered in exactly 10 minutes is not counted as on time. The strict rate is **65.0905%**.

The standard definition is used for the main Part B cluster, time-band and category comparisons. The strict measure is reported separately to show how the result changes when the boundary excludes exactly 10 minutes. Unless explicitly stated otherwise, “on-time rate” below refers to the standard `<= 10` definition.

## 3. Time-of-Day Diagnosis

Evening is the weakest time band.

| Time band | Orders | On-time rate | Mean delivery time |
|---|---:|---:|---:|
| Evening | 2,757 | 54.23% | 10.49 min |
| Lunch | 2,272 | 84.64% | 8.26 min |
| Morning | 1,914 | 91.22% | 7.75 min |
| Afternoon | 1,791 | 91.57% | 7.69 min |

Evening performance is 37.34 percentage points below Afternoon performance.

Evening also has the largest order volume. This combination makes it an important operational priority.

However, these results establish an association, not proof that order volume or staffing shortages cause the delays.

## 4. Product Category Diagnosis

Fruits & Vegetables has the lowest on-time rate.

| Category | Orders | On-time rate |
|---|---:|---:|
| Fruits & Vegetables | 1,891 | 62.82% |
| Dairy & Bread | 2,645 | 81.85% |
| Snacks & Beverages | 2,091 | 81.97% |
| Household | 1,064 | 82.24% |
| Personal Care | 1,043 | 82.65% |

Fruits & Vegetables performs 19.83 percentage points below Personal Care.

This may indicate additional picking, checking or handling complexity. However, the dataset does not directly measure picking time or product-handling steps. The operational cause remains unknown.

## 5. Cluster Diagnosis

| Cluster | Orders | On-time rate |
|---|---:|---:|
| Andheri | 1,463 | 64.94% |
| Koramangala | 1,482 | 71.86% |
| Whitefield | 1,447 | 76.57% |
| Powai | 1,437 | 84.20% |
| HSR Layout | 1,456 | 85.03% |
| Thane | 1,449 | 85.09% |

Andheri is the weakest cluster, while Thane is the strongest.

Bengaluru does not have a uniform performance problem: Koramangala and Whitefield perform below HSR Layout.

Similarly, Mumbai performance varies considerably between Andheri, Powai and Thane.

Therefore, city-level averages alone can hide important local operational problems. Cluster and time-band combinations provide more useful diagnostic detail.

## 6. Statistical Test 1: Bottleneck vs Other Orders

### Question

Do the three weakest cluster-time combinations have higher average delivery times than all other orders?

### Hypotheses

- H0: Average delivery time outside the selected bottlenecks is greater than or equal to average delivery time inside them.
- H1: Average delivery time outside the selected bottlenecks is lower than average delivery time inside them.

### Results

| Measure | Result |
|---|---:|
| Orders outside bottlenecks | 7,411 |
| Orders inside bottlenecks | 1,323 |
| Mean outside | 8.1374 min |
| Mean inside | 12.0907 min |
| Difference | 3.9533 min |
| Welch t-statistic | -52.8482 |
| Degrees of freedom | 1,676.2445 |
| One-tailed p-value | Less than 0.0001 |

### Decision

At a 5% significance level, reject H0.

The selected bottleneck orders have substantially higher average delivery times than the remaining orders.

### Type I error

A Type I error would mean concluding that the selected bottleneck orders have higher average delivery times when this difference does not genuinely exist in the underlying population.

### Important limitation

The three bottleneck combinations were selected because they had the worst observed on-time rates in this same dataset. Testing them on the same data introduces post-selection bias.

Consequently, the very small p-value should not be treated as independent confirmation of the bottleneck selection. A separate validation period would provide stronger evidence.

## 7. Statistical Test 2: Thane vs Powai

### Question

Is Thane's average delivery time lower than Powai's?

### Hypotheses

- H0: Thane's average delivery time is greater than or equal to Powai's.
- H1: Thane's average delivery time is lower than Powai's.

### Results

| Measure | Result |
|---|---:|
| Thane mean delivery time | 8.2602 min |
| Powai mean delivery time | 8.3104 min |
| Welch t-statistic | -0.6139 |
| Degrees of freedom | 2,882.7790 |
| One-tailed p-value | 0.2697 |

### Decision

At a 5% significance level, fail to reject H0.

There is insufficient statistical evidence to conclude that Thane is faster than Powai.

This does not prove that both clusters have identical performance.

### Type II error

A Type II error would mean failing to identify a genuine difference in delivery performance when one actually exists.

## 8. Signal vs Noise

The analysis identifies three useful operational signals:

1. Evening is the weakest time band and has the highest order volume.
2. Andheri Evening and Koramangala Evening are particularly weak combinations.
3. Fruits & Vegetables has substantially lower on-time performance than other categories.

The Thane-Powai comparison does not provide sufficient evidence of a difference in the tested direction.

These findings identify where performance is weak, but they do not establish why it is weak.

Potential explanations such as rider availability, store picking capacity, distance, traffic and order complexity require further analysis and operational validation.

## 9. Diagnostic Conclusion

The 10-minute delivery promise does not break uniformly across the network.

The strongest diagnostic priorities are:

- Investigate evening operations in Andheri and Koramangala.
- Investigate the lunch-time performance of Whitefield.
- Examine the picking and handling process for Fruits & Vegetables.
- Validate operational explanations using additional data before treating them as proven causes.

Part B establishes the locations, time periods and categories requiring attention. Part C will examine relationships between operational variables and delivery time to estimate potential improvement opportunities.

## 10. Limitations

- The dataset is synthetic and does not represent verified Blinkit operational records.
- Observational associations do not establish causation.
- The bottleneck significance test has post-selection bias.
- The analysis does not directly measure traffic, picking time, rider waiting time or store-level capacity.
- Results should be validated using a separate time period or controlled operational experiment.
