# Part C — Predictive Analysis and Operational Recommendations

## 1. Objective

Part C examines the factors associated with delivery time, estimates potential operational improvement opportunities, and identifies clusters where the model does not fully explain delivery performance.

The analysis uses 8,734 cleaned orders. The regression results show associations, not proof of causation.

## 2. Correlation Analysis

Key correlation findings:

| Variables | Correlation |
|---|---:|
| Delivery time and distance | +0.5977 |
| Delivery time and evening peak | +0.4511 |
| Delivery time and items | +0.2376 |
| Delivery time and Fruits & Vegetables | +0.2409 |
| Delivery time and rider availability ratio | -0.4290 |
| Rider availability ratio and evening peak | -0.9607 |
| Items and distance | -0.0158 |

Distance has the strongest positive simple correlation with delivery time among the listed operational factors.

The very strong negative correlation between rider availability ratio and evening peak (-0.9607) indicates substantial overlap between these variables. Including both in the same regression can make their individual coefficients unstable.

Correlation does not establish causation.

## 3. Regression Analysis

### Full model

The initial model included five predictors:

- Items
- Distance in kilometres
- Evening peak indicator
- Fruits & Vegetables indicator
- Riders per open order

Results:

- Observations: 8,734
- R-squared: 0.6792
- Evening peak coefficient: +2.7852 minutes
- Rider availability ratio coefficient: +0.2662 minutes
- Rider coefficient p-value: approximately 0.0447

The rider coefficient changes direction compared with its negative simple correlation. This is consistent with the substantial overlap between rider availability and evening peak.

### Final model

The final model excludes riders per open order to reduce the multicollinearity concern.

| Predictor | Coefficient (minutes) |
|---|---:|
| Intercept | 2.4396 |
| Items | +0.3472 |
| Distance (km) | +2.0674 |
| Evening peak | +2.5454 |
| Fruits & Vegetables | +1.5656 |

Model R-squared: 0.6790

Observations: 8,734

Interpretation:

- Each additional item is associated with approximately 0.3472 additional delivery minutes, holding other included predictors constant.
- Each additional kilometre is associated with approximately 2.0674 additional delivery minutes.
- Evening peak orders are associated with approximately 2.5454 additional minutes.
- Fruits & Vegetables orders are associated with approximately 1.5656 additional minutes.

The final model explains approximately 67.90% of the observed variation in delivery time.

The small change in R-squared after removing the rider variable suggests that the model retains almost the same explanatory power.

Displayed p-values rounded to 0.0000 should not be interpreted as literally zero.

## 4. Operational Improvement Opportunities

The model-based scenario estimates produce the following ranking:

| Rank | Improvement opportunity | Estimated aggregate minutes |
|---|---|---:|
| 1 | Reduce delivery radius by 0.5 km | 9,028.50 |
| 2 | Improve evening peak capacity | 7,017.75 |
| 3 | Improve Fruits & Vegetables picking | 2,960.51 |

These are simplified scenario estimates, not guaranteed achievable savings.

The estimates assume the relevant model-associated delay component can be fully eliminated. In particular, a 0.5 km reduction across every order is an illustrative scenario and may not be operationally feasible.

The three estimates should not be added together or presented as a guaranteed total saving.

### Recommended operational priorities

1. **Evening peak capacity:** Review staffing, rider availability, and order allocation during evening peak periods. Part B identifies evening performance as a major weakness.
2. **Delivery radius:** Review serviceability boundaries and identify stores where shorter delivery distances are operationally feasible.
3. **Fruits & Vegetables picking:** Review picking processes, inventory readiness, and preparation time for this category.

Although the simplified model ranks radius reduction first, evening capacity should be an early operational priority because Part B independently identifies severe evening bottlenecks.

## 5. Residual Analysis

Residual means actual delivery time minus model-predicted delivery time.

| Cluster | Average residual (minutes) |
|---|---:|
| Andheri | +0.9345 |
| Koramangala | +0.3145 |
| Whitefield | +0.1895 |
| Powai | -0.4657 |
| HSR Layout | -0.4916 |
| Thane | -0.4986 |

Andheri is the only cluster with an average residual greater than +0.5 minutes.

This indicates that actual delivery times in Andheri are slower than the model predicts, suggesting that additional cluster-specific factors may be missing.

The analysis does not establish the cause. Further investigation into store processes, local traffic, rider availability, and operational conditions is required.

## 6. Recommended Experiment

Before implementing changes across all stores, conduct a controlled operational experiment.

**Hypothesis**

- H0: Improved evening staffing does not increase the on-time delivery rate.
- H1: Improved evening staffing increases the on-time delivery rate.

**Experiment design**

1. Define eligible stores or shifts and collect a pre-intervention baseline for the primary metric and guardrails.
2. Pair or stratify comparable stores/shifts using baseline order volume and on-time performance.
3. **Randomly assign** units within those comparable groups to treatment or control. The control group continues current operations; the treatment group receives the additional evening capacity intervention.
4. Run both groups over the same calendar period, covering comparable weekdays and weekends. Keep other operating changes consistent where feasible and record any deviations.
5. Compare the change in on-time delivery percentage between treatment and control groups. Report group sizes, baseline values, treatment-period values and the estimated difference.
6. Pre-specify a two-sided significance level of **alpha = 0.05** and the analysis method before examining the results.

**Primary metric:** On-time delivery percentage, using the standard definition of delivery time less than or equal to 10 minutes.

**Hypotheses:**
- H0: The treatment does not improve the on-time delivery rate compared with control (treatment-control difference is less than or equal to zero).
- H1: The treatment improves the on-time delivery rate compared with control (treatment-control difference is greater than zero).

**Guardrails:** Cancellation rate, customer experience and rider safety.

Random assignment supports a causal comparison only if assignment is implemented as planned and there is no material contamination or differential attrition. The experiment should be evaluated before expanding the intervention.

## 7. Limitations

- The dataset is synthetic and does not represent verified Blinkit operational records.
- Regression coefficients show adjusted associations, not causal effects.
- Correlated predictors can create coefficient instability.
- Improvement estimates depend on simplified assumptions.
- Cluster residuals identify unexplained variation but do not identify its cause.
- Real operational implementation requires pilot testing and validation.

## 8. Conclusion

Distance, evening peak conditions, order size, and Fruits & Vegetables orders are associated with delivery time.

Evening capacity, delivery radius, and category-specific picking processes are the three recommended areas for operational improvement.

The next step is to test interventions through controlled experiments and validate whether they improve the on-time delivery rate without harming operational guardrails.
