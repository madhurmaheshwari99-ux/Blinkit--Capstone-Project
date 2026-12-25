
# Blinkit Delivery SLA — KPI Tree

## 1. North Star Metric

**On-time delivery percentage: 77.9025%**

Formula:

Orders delivered in 10 minutes or less / Total clean orders × 100.

Business value: Measures how consistently the operation fulfils its 10-minute delivery promise.

Owner: City Operations Head.

## 2. Influencing Metrics

### A. Evening Peak Order Share

Formula: Evening peak orders / Total clean orders × 100.

Value: 31.5663%.

Interpretation: Approximately 31.57% of clean orders fall in the evening peak. An increase in evening demand may create additional operational pressure, but this dataset alone cannot establish causation.

Owner: City Operations Manager.

### B. Fruits & Vegetables Order Share

Formula: Fruits & Vegetables orders / Total clean orders × 100.

Value: 21.6510%.

Interpretation: Approximately 21.65% of orders belong to Fruits & Vegetables. This category can be investigated for potential differences in picking and preparation time.

Owner: Category Operations Manager.

### C. Bengaluru Order Share

Formula: Bengaluru orders / Total clean orders × 100.

Value: 50.2061%.

Interpretation: Bengaluru contributes approximately 50.21% of clean orders. Its delivery performance should be monitored separately rather than relying only on the overall average.

Owner: Bengaluru City Operations Manager.

## 3. Guardrail Metrics

### A. Strict On-Time Percentage

Formula: Orders delivered in less than 10 minutes / Total clean orders × 100.

Value: 65.0905%.

Why it matters: The official SLA counts exactly 10 minutes as successful. Strict on-time performance provides an additional measure of delivery speed and helps detect deterioration near the SLA boundary.

Owner: Operations Performance Manager.

### B. Median Delivery Time

Formula: Median of clean delivery times.

Value: 9.0000 minutes.

Why it matters: The median helps monitor typical delivery performance and prevents the average alone from hiding the distribution of delivery times.

Owner: City Operations Manager.

### C. Blank Delivery Time Share

Formula: Blank delivery times after deduplication / Rows after deduplication × 100.

Value: 2.9556%.

Why it matters: Missing delivery times reduce the number of orders available for SLA measurement. A rising missing-data rate could make reported performance misleading.

Owner: Data Quality Manager.

## 4. How the KPI Tree Should Be Interpreted

The North Star is on-time delivery percentage.

Order mix by evening peak, category and city provides context for investigating differences in performance. These are diagnostic indicators, not proven causes.

Guardrails ensure that improvements in the headline SLA do not hide weaker strict delivery performance, slower typical delivery or deteriorating data quality.

## 5. Type of Analytics

**Part A — Descriptive Analytics:** Explains what happened in the cleaned order dataset and establishes reliable performance metrics.

**Part B — Diagnostic Analytics:** Investigates where delivery performance is weaker and tests selected differences statistically.

**Part C — Predictive and Prescriptive Analytics:** Uses regression to estimate relationships and potential minutes saved by proposed operational changes. These estimates support prioritisation but do not establish causal effects.
