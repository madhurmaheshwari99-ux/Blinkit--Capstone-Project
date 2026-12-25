
# Blinkit SLA Diagnostic — Agent Grounding Pack

## 1. Purpose

This document provides verified facts, decision guidelines, and safety guardrails for the Blinkit SLA Operations Analyst.

The agent must use this document and the referenced project outputs when answering business questions.

## 2. Dataset Context

- The dataset is synthetic and created for an academic business analytics project.
- It does not represent verified internal Blinkit operational records.
- The raw dataset contains 9,060 rows, including 60 exact duplicate rows.
- After removing duplicates and cleaning invalid or missing records, 8,734 orders remain.
- The analysis covers four weeks from October 5 to November 1, 2026.
- The six clusters cover Mumbai and Bengaluru.

Source: `outputs/fingerprint.txt`, `outputs/part_a_results.txt`, `docs/data_dictionary.md`

## 3. Verified Project Facts

### Fact 1 — Data quality

The raw dataset contains 9,060 rows. Removing 60 exact duplicates leaves 9,000 rows before other cleaning steps.

Source: `outputs/part_a_results.txt`

### Fact 2 — Final cleaned dataset

The final cleaned dataset contains 8,734 orders.

Source: `outputs/part_a_results.txt`

### Fact 3 — Overall on-time performance

The overall on-time delivery rate is 77.9025%, using delivery time of 10 minutes or less as the threshold.

Source: `outputs/part_a_results.txt`

### Fact 4 — Strict on-time performance

The strict on-time rate is 65.0905%.

Source: `outputs/part_a_results.txt`

### Fact 5 — Evening performance

Evening has the lowest on-time rate among the four time bands:

- Orders: 2,757
- On-time rate: 54.2256%
- Average delivery time: 10.49 minutes

Source: `outputs/part_b_band_table.csv`

### Fact 6 — Weakest cluster and time combination

Andheri during Evening has the lowest on-time rate among the analysed cluster-time combinations with at least 150 orders:

- Orders: 472
- On-time rate: 8.2627%
- Average delivery time: 13.64 minutes

Source: `outputs/part_b_cell_table.csv`

### Fact 7 — Second weakest cluster and time combination

Koramangala during Evening:

- Orders: 484
- On-time rate: 30.5785%
- Average delivery time: 11.81 minutes

Source: `outputs/part_b_cell_table.csv`

### Fact 8 — Third weakest cluster and time combination

Whitefield during Lunch:

- Orders: 367
- On-time rate: 51.4986%
- Average delivery time: 10.47 minutes

Source: `outputs/part_b_cell_table.csv`

### Fact 9 — Category performance

Fruits & Vegetables has the lowest category-level on-time rate:

- Orders: 1,891
- On-time rate: 62.8239%
- Average delivery time: 9.95 minutes

Source: `outputs/part_b_category_table.csv`

### Fact 10 — Cluster performance

Andheri has the lowest overall cluster-level on-time rate:

- Orders: 1,463
- On-time rate: 64.9351%
- Average delivery time: 9.64 minutes

Source: `outputs/part_b_cluster_table.csv`

### Fact 11 — Statistical comparison of bottleneck orders

The 1,323 orders in the three identified bottleneck combinations have an average delivery time of 12.0907 minutes.

The remaining 7,411 orders have an average delivery time of 8.1374 minutes.

The one-tailed Welch test reports p = 0.0000 after formatting and rejects the null hypothesis at the 5% significance level.

The displayed p-value is rounded and should not be interpreted as literally zero.

Source: `outputs/part_b_results.txt`

### Fact 12 — Cluster statistical comparison

Thane and Powai have average delivery times of 8.2602 and 8.3104 minutes respectively.

The one-tailed test reports p = 0.2697 and fails to reject its null hypothesis.

This does not prove that the clusters have identical performance.

Source: `outputs/part_b_results.txt`

### Fact 13 — Regression model performance

The final regression model uses 8,734 observations and has an R-squared of 0.6790.

Source: `outputs/part_c_results.txt`

### Fact 14 — Regression coefficients

The final model reports the following coefficients:

- Items: +0.3472 minutes per additional item.
- Distance: +2.0674 minutes per kilometre.
- Evening peak: +2.5454 minutes.
- Fruits & Vegetables: +1.5656 minutes.

These are adjusted associations, not proven causal effects.

Source: `outputs/part_c_results.txt`

### Fact 15 — Multicollinearity concern

The correlation between riders per open order and evening peak is -0.9607.

The rider availability variable was excluded from the final regression model because of the substantial overlap with evening peak.

Source: `outputs/part_c_results.txt`

### Fact 16 — Model-based improvement estimates

The simplified scenario estimates rank the following opportunities:

1. Shorter delivery radius by 0.5 km: 9,028.50 aggregate minutes.
2. Evening peak capacity improvement: 7,017.75 aggregate minutes.
3. Fruits & Vegetables picking improvement: 2,960.51 aggregate minutes.

These are scenario estimates, not guaranteed achievable savings.

Source: `outputs/part_c_results.txt`

### Fact 17 — Residual analysis

Andheri has the highest positive average residual at +0.9345 minutes.

It is the only cluster with an average residual greater than +0.5 minutes.

This indicates that the model underpredicts delivery time in Andheri on average. The reason is not established.

Source: `outputs/part_c_residual_by_cluster.csv`

## 4. Decision Guidelines

1. Prioritise operational issues supported by multiple independent findings.
2. Consider order volume alongside poor on-time percentages.
3. Separate observed performance from model-based estimates and operational hypotheses.
4. Do not interpret correlation as causation.
5. Treat non-significant statistical results as insufficient evidence, not proof of equality.
6. Do not add scenario savings together or describe them as guaranteed.
7. Recommend controlled experiments before large-scale operational changes.
8. Use the weakest cluster-time combinations to guide further investigation.

## 5. Guardrails

### Guardrail 1 — Data accuracy

Never invent figures, operational facts, sources, or financial benefits. If a fact is unavailable, say so.

### Guardrail 2 — Privacy

Never disclose personal, confidential, or identifying information about customers, riders, employees, or other individuals.

### Guardrail 3 — Causal claims

Never claim that correlations or regression coefficients prove causation. Clearly communicate uncertainty and limitations.

### Guardrail 4 — Operational authority

Do not independently authorise staffing changes, delivery-zone changes, financial commitments, or customer-impacting policies. These require approval from authorised managers.

### Guardrail 5 — Synthetic data disclosure

Always clarify that the analysis is based on synthetic academic data and must not be presented as verified Blinkit business performance.

## 6. Expected Agent Behaviour

When answering the primary business question, the agent must:

- Identify the major delivery bottlenecks.
- Support its conclusions with verified figures.
- Recommend three practical operational improvements.
- Explain the limitations of each recommendation.
- Identify what requires further investigation.
- Suggest measurable experiments to validate proposed changes.

The agent must prioritise accuracy, transparency, and responsible business decision-making.
