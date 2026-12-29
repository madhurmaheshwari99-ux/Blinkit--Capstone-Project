
# Baseline Agent Run

## Prompt

Where is Blinkit's 10-minute delivery promise breaking in Mumbai and Bengaluru, and which three operational fixes should operations make first?

## Baseline ChatGPT Response

# **Blinkit 10-Minute Delivery SLA Diagnostic**

Business Operations Analysis | Mumbai & Bengaluru | Four-week synthetic dataset

## **1. Executive summary**

**The 10-minute delivery promise is breaking primarily in specific dark-store clusters during high-demand periods, rather than uniformly across Mumbai and Bengaluru.**

The analysis of the project dataset (October 5–November 1, 2026) identifies three major problem areas:

- **Andheri, Mumbai – Evening:** The most severe bottleneck.
- **Koramangala, Bengaluru – Evening:** A significant evening-capacity problem.
- **Whitefield, Bengaluru – Lunch:** A separate daytime bottleneck.

The cleaned dataset contains 8,734 orders.

Overall on-time rate (≤10 min)

# **77.90%**

6,802? No — percentage only; order count not established here.

Strict on-time rate (<10 min)

# **65.09%**

Stricter SLA interpretation

Average delivery time

# **8.74 min**

Clean orders

Three bottleneck cells

# **1,323**

15.15% of clean orders

The important finding is that a city-wide average hides substantial local variation. Andheri has the weakest cluster-level performance in Mumbai, while Koramangala and Whitefield are the weakest Bengaluru clusters.

**Management conclusion:** Prioritise evening capacity in Andheri and Koramangala, followed by targeted lunch-period operations in Whitefield. Do not respond by increasing rider speed or imposing more aggressive delivery targets.

*Important scope note: these are results from the assignment's synthetic dataset, not Blinkit's actual operational records.*

## **2. Key delivery bottlenecks**

### **A. Cluster-level performance**

| Cluster     | City      | On-time rate | Mean delivery |
| ----------- | --------- | ------------ | ------------- |
| Andheri     | Mumbai    | 64.94%       | 9.64 min      |
| Koramangala | Bengaluru | 71.86%       | 9.06 min      |
| Whitefield  | Bengaluru | 76.57%       | 8.85 min      |
| Powai       | Mumbai    | 84.20%       | —             |
| HSR Layout  | Bengaluru | 85.03%       | —             |
| Thane       | Mumbai    | 85.09%       | —             |

Source: Part B cluster analysis. Dashes indicate values not available in the retrieved results.

The difference between Andheri and Thane is approximately **20.15 percentage points**.

This is operationally important: Mumbai should not be treated as one underperforming market. Andheri requires intervention, while Thane is performing substantially better.

Similarly, Bengaluru's problem is concentrated in Koramangala and Whitefield, rather than being uniform across its clusters.

### **B. Three worst cluster × time combinations**

**1. Andheri – Evening**

# **8.26%**

Most critical

On-time delivery rate

- Orders: 472
- Average delivery: 13.64 minutes
- Approximately 91.74% of orders miss the 10-minute threshold.

  **2. Koramangala – Evening**
  # **30.58%**
  On-time delivery rate
- Orders: 484
- Average delivery: 11.81 minutes
- Approximately 69.42% miss the threshold.

  **3. Whitefield – Lunch**
  # **51.50%**
  On-time delivery rate
- Orders: 367
- Average delivery: 10.47 minutes
- Approximately 48.50% miss the threshold.

The fourth-lowest cell is Powai–Evening at 70.17%.

The gap between the third and fourth bottlenecks is 18.67 percentage points. This indicates a meaningful separation between the three worst operating conditions and the next weakest cell.

### **C. What these patterns suggest**

**Bottleneck 1: Evening capacity imbalance**

Andheri and Koramangala both experience severe evening deterioration.

Possible operational explanations:

- Insufficient rider availability relative to open orders.
- Order dispatch volumes exceeding store fulfilment capacity.
- Congestion at picking and packing stations.
- Rider allocation delays during demand spikes.

These are hypotheses, not proven causes.

**Bottleneck 2: Whitefield lunch operations**

Whitefield's lunch performance suggests that the problem is not exclusively an evening issue.

Possible explanations include:

- Lunch demand concentration.
- Staffing or shift-transition gaps.
- Product availability and picking delays.
- Distance or delivery-route constraints.

**Bottleneck 3: Aggregate reporting hides local problems**

The cluster averages already reveal substantial variation, but combining cluster and time band exposes more severe pockets.

For example, Andheri's 64.94% overall on-time rate is concerning, but its evening rate falls to just 8.26%.

This is why operational reporting should use:

`City → Cluster → Time band → Category`

rather than relying on a single city-wide SLA percentage.

## **3. Three recommended operational fixes**

The following are my recommended interventions based on the observed bottlenecks. They are operational priorities, not claims that the dataset has established their causal impact.

### **Priority 1 — Introduce demand-based evening rider capacity**

Highest priority

**Target:** Andheri and Koramangala, evening peak.

Actions:

- Forecast order demand by 30-minute interval.
- Schedule additional rider availability before the evening surge.
- Monitor riders per open order.
- Trigger capacity alerts when open orders exceed available fulfilment capacity.
- Improve dispatch allocation to minimise rider waiting time.

**Why first?**

The two evening bottlenecks account for 956 orders:

472 + 484 = 956.

Together, they represent approximately 10.95% of all clean orders, and both have exceptionally weak SLA performance.

The intervention should address capacity imbalance without encouraging unsafe riding.

### **Priority 2 — Improve store picking and packing productivity**

**Target:** Whitefield during lunch; subsequently Andheri and Koramangala.

Actions:

- Measure order placement-to-picking-start time.
- Track picking completion and packing completion separately.
- Introduce better shelf-location sequencing.
- Identify frequently ordered products that cause picking delays.
- Schedule adequate picking staff during lunch and evening peaks.

**Why second?**

Whitefield's lunch performance demonstrates that adding evening rider capacity alone will not solve every bottleneck.

Store fulfilment is another important operational stage. **External-context claim — not verified by assignment evidence:** The original baseline response stated that Blinkit's published FAQ describes a pick-and-pack process of approximately two minutes. This claim is not supported by the synthetic dataset or project grounding files. The dataset does not contain separate picking and packing timestamps, so picking duration cannot be confirmed from this analysis.



Therefore, this fix should begin with measurement before investing in additional equipment or staff.

### **Priority 3 — Optimise delivery radius and store-level coverage**

**Target:** Underperforming micro-markets, particularly Andheri and Whitefield.

Actions:

- Review actual delivery distance by store and time band.
- Identify orders served from less suitable stores.
- Rebalance service areas where neighbouring stores have spare capacity.
- Evaluate whether selected high-delay pockets need improved dark-store coverage.
- Track the impact of any radius adjustment on order availability and sales.

**Why third?**

A shorter distance can reduce last-mile travel time, but only where distance is a meaningful contributor to delay.

Blinkit's disclosed operating model uses neighbourhood stores and a last-mile delivery network.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://nsearchives.nseindia.com\&sz=32)

Financial Statements+1



Do not indiscriminately reduce delivery radii: this could reduce customer coverage, sales and order density.

## **4. Supporting evidence and analytical reasoning**

### **A. Dataset quality**

Before drawing conclusions, the raw dataset was cleaned.

| Data-quality measure                 | Result |
| ------------------------------------ | ------ |
| Original records                     | 9,060  |
| Duplicate rows removed               | 60     |
| Clean records                        | 8,734  |
| Blank delivery times                 | 266    |
| Impossible delivery values corrected | 23     |
| Impossible distance values corrected | 42     |

This matters because duplicate orders, missing delivery times and impossible values could distort delivery averages and SLA calculations.

### **B. Overall operational picture**

| Metric                  | Result     |
| ----------------------- | ---------- |
| Mumbai orders           | 4,349      |
| Bengaluru orders        | 4,385      |
| Overall SLA achievement | 77.90%     |
| Strict SLA achievement  | 65.09%     |
| Mean delivery time      | 8.7362 min |
| Median delivery time    | 9 min      |

The difference between the standard and strict SLA readings is 12.81 percentage points.

The distinction matters because:

- Standard SLA: delivery time ≤10 minutes.
- Strict SLA: delivery time less than 10 minutes.

Management must agree on one definition before comparing performance across stores.

### **C. Evidence-to-decision mapping**

| Evidence                    | Operational interpretation   | Recommended response          |
| --------------------------- | ---------------------------- | ----------------------------- |
| Andheri evening: 8.26%      | Severe evening failure       | Increase peak capacity        |
| Koramangala evening: 30.58% | Significant evening failure  | Improve capacity and dispatch |
| Whitefield lunch: 51.50%    | Daytime fulfilment problem   | Improve picking and staffing  |
| Andheri overall: 64.94%     | Persistent cluster weakness  | Review store-level operations |
| Thane overall: 85.09%       | Better-performing comparison | Study operating practices     |

### **D. Statistical confidence**

The project also requires Welch's one-tailed test comparing the three worst cells against the remaining orders.

The correct hypotheses are:

- H0: Other orders have an average delivery time greater than or equal to bottleneck orders.
- H1: Other orders have a lower average delivery time.
- Significance threshold: 0.05.

However, I do not have the actual Part B p-value in the available results. Therefore, I will not claim that the statistical test confirmed significance.

There is another important issue: the three bottleneck cells were selected because they had the worst observed performance. Testing them against the remaining orders can overstate the strength of the evidence.

### **E. Model-based validation still required**

Part C of the project is designed to estimate the minutes saved through three interventions:

1. Additional evening capacity.
2. Improved fruits-and-vegetables picking.
3. Reducing average delivery distance by 0.5 km.

The actual regression coefficients, model fit, minutes-saved estimates and residual results are not available in the retrieved project outputs.

Consequently, the three operational priorities above are based on Part B evidence and operational reasoning. They should not be represented as the final Part C model ranking.

## **5. Risks and limitations**

| Risk / limitation                | Why it matters                                    | Mitigation                                  |
| -------------------------------- | ------------------------------------------------- | ------------------------------------------- |
| Synthetic dataset                | Does not represent actual Blinkit operations      | Validate against production data            |
| Only four weeks of data          | Seasonal and longer-term patterns are missing     | Analyse 8–12 weeks or more                  |
| No picking timestamps            | Cannot isolate store fulfilment delays            | Capture stage-level timestamps              |
| No traffic information           | Cannot isolate road congestion                    | Add route and traffic data                  |
| No staffing schedule             | Cannot confirm staff shortages                    | Integrate shift and attendance data         |
| Correlation, not causation       | Poor performance does not prove its cause         | Run controlled experiments                  |
| SLA boundary ambiguity           | ≤10 and less than 10 produce different results    | Standardise KPI definitions                 |
| Potential rider safety trade-off | Speed improvements could create unsafe incentives | Monitor safety and service quality together |

**External-context claim — not verified by assignment evidence:** The original baseline response stated that Blinkit removed its advertised 10-minute delivery tagline in January 2026. This statement is not supported by the synthetic dataset or the project grounding files and must not be treated as a project finding. The safety recommendation should stand on its own: prioritise reliable fulfilment and monitor rider safety rather than encouraging unsafe speed.



## **Final recommendation to the Regional Operations Director**

My recommendation is to implement the following sequence:

1

**Evening capacity optimisation**

Focus on Andheri and Koramangala. Fix the most severe and concentrated SLA failures first.

2

**Store picking and packing optimisation**

Focus on Whitefield lunch operations and investigate fulfilment delays in the two evening bottleneck clusters.

3

**Delivery radius and coverage optimisation**

Investigate distance-related delays and rebalance service areas where operationally justified.

**First 30-day execution plan**

- Week 1: Establish cluster-level baselines and measure order-stage delays.
- Week 2: Pilot additional evening capacity in Andheri and Koramangala.
- Week 3: Pilot improved picking operations in Whitefield.
- Week 4: Compare treatment and control groups, evaluate results and decide whether to scale.

Track on-time percentage, average delivery time, median delivery time, cost per order, cancellation rate and rider safety indicators.

**My final business judgement:** Blinkit's biggest problem in this dataset is not a uniform shortage of delivery capacity across two cities. It is an uneven distribution of operational performance across specific clusters and time windows. Operations should fix those concentrated failures before investing in broad city-wide expansion or blanket staffing increases.

*Analyst's note:* This is a defensible preliminary executive diagnosis using the available Part A and Part B results. To make it a fully evidence-backed final submission, the missing `outputs/part_c_results.txt`, `outputs/part_b_results.txt` and relevant CSV tables should be used to validate the statistical tests and quantify the three fixes in estimated minutes saved. I would not invent those numbers.

If you share those three output files, I can turn this into a fully quantified final executive memo with the exact model-based savings and priority ranking.&#x20;
