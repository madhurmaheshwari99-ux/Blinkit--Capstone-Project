
# Chart Specification

## Dashboard Title
Blinkit Delivery SLA Diagnostic: Where the 10-Minute Promise Breaks

## Audience
City Operations Head and Regional Operations Managers.

## Dashboard Purpose
Identify the weakest delivery clusters, time periods and product categories, and prioritise operational interventions.

---

## Chart 1: On-Time Delivery Rate by Cluster and Time Band

### Business Question
Which cluster and time combination has the weakest on-time delivery performance?

### Chart Type
Heatmap.

### Data Source
outputs/part_b_cell_table.csv

### Dimensions
- Rows: Cluster
- Columns: Time band
- Values: On-time delivery percentage

### Key Values to Highlight

| Cluster | Time band | Orders | On-time rate |
|---|---|---:|---:|
| Andheri | Evening | 472 | 8.26% |
| Koramangala | Evening | 484 | 30.58% |
| Whitefield | Lunch | 367 | 51.50% |

### Visual Rules
- Use a sequential colour scale from low to high performance.
- Use a colour-blind-friendly palette.
- Avoid rainbow colour scales.
- Label percentages clearly.
- Use a zero baseline for any accompanying bar comparison.
- Do not truncate the percentage scale in a way that exaggerates differences.

### Interpretation
Andheri Evening is the most severe bottleneck, followed by Koramangala Evening and Whitefield Lunch.

---

## Chart 2: On-Time Rate by Time Band

### Business Question
How does delivery performance change throughout the day?

### Chart Type
Horizontal bar chart.

### Data Source
outputs/part_b_band_table.csv

### X-Axis
On-time delivery rate (%), starting at zero and ending at 100%.

### Y-Axis
Time band.

### Values

| Time band | Orders | On-time rate |
|---|---:|---:|
| Evening | 2757 | 54.23% |
| Lunch | 2272 | 84.64% |
| Morning | 1914 | 91.22% |
| Afternoon | 1791 | 91.57% |

### Visual Rules
- Use one consistent colour for all bars, with a distinct highlight for Evening.
- Show data labels at bar ends.
- Start the quantitative axis at zero.
- Keep the scale consistent at 0–100%.
- Avoid 3D effects and unnecessary decoration.

### Interpretation
Evening performance is substantially weaker than other time bands. Its on-time rate is 37.34 percentage points below Afternoon.

---

## Chart 3: Model-Based Improvement Opportunities

### Business Question
Which simplified intervention scenario produces the largest estimated aggregate order-minute opportunity?

### Chart Type
Horizontal bar chart.

### Data Source
outputs/part_c_results.txt

### X-Axis
Estimated aggregate order-minutes.

### Y-Axis
Proposed intervention.

### Values

| Intervention | Estimated order-minutes |
|---|---:|
| Shorter delivery radius by 0.5 km | 9028.50 |
| Evening peak capacity | 7017.75 |
| Fruits & Vegetables picking | 2960.51 |

### Visual Rules
- Use a zero baseline.
- Use a consistent single-colour scale.
- Label values clearly.
- Add a note that these are simplified model-based scenario estimates.
- Do not present the estimates as guaranteed savings or combine them as certain benefits.

### Interpretation
The shorter-radius scenario has the largest theoretical estimate. Evening capacity may nevertheless be the first practical intervention because Part B identifies severe evening bottlenecks.

---

## Dashboard Layout

### Top Row
- Overall on-time delivery rate: 77.90%.
- Strict on-time delivery rate: 65.09%.
- Clean orders analysed: 8,734.
- Average delivery time: 8.74 minutes.

### Middle Row
- Chart 1: Cluster and time-band heatmap.
- Chart 2: Time-band on-time performance.

### Bottom Row
- Chart 3: Model-based improvement opportunities.
- Key operational recommendations and limitations.

### Suggested Filters
- City
- Cluster
- Time band
- Category
- Date

### Data and Interpretation Guardrails
- Use the cleaned dataset only.
- Display order counts alongside percentages.
- Distinguish percentage points from percentage changes.
- Clearly label synthetic data.
- Distinguish observed performance from regression-based estimates.
- Do not imply causation from correlation or regression.
- State that operational improvements require controlled experiments.
