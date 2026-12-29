
# **Blinkit SLA Operations Analyst**

## **Where is Blinkit's 10-minute delivery promise breaking, and which three fixes should operations make first?**



Priority: Evening operations

Level 3 — Operations Co-pilot



## **1. Executive Summary**

Blinkit's 10-minute delivery promise is breaking primarily during **evening operations in Andheri (Mumbai) and Koramangala (Bengaluru)**, with an additional performance gap in Whitefield during lunch.

The biggest concern is Andheri, where only **8.26% of evening orders** meet the 10-minute delivery target.

Three operational improvements should be investigated first:

1. Reduce delivery distance through a controlled delivery-radius optimisation.
2. Improve evening peak capacity and operational readiness.
3. Improve Fruits & Vegetables picking and order preparation.

These priorities are supported by the observed performance gaps and model-based scenario estimates.

**Important:** This analysis uses synthetic academic data created for the BITSoM project. It does not represent verified internal Blinkit operational performance.

## **2. Key Evidence — Where is the SLA breaking?**

### **A. Worst-performing cluster and time combinations**

| Location               | Time    | Orders | On-time rate | Avg. delivery |
| ---------------------- | ------- | ------ | ------------ | ------------- |
| Andheri, Mumbai        | Evening | 472    | **8.26%**    | 13.64 min     |
| Koramangala, Bengaluru | Evening | 484    | **30.58%**   | 11.81 min     |
| Whitefield, Bengaluru  | Lunch   | 367    | **51.50%**   | 10.47 min     |



Critical

&#x20;Andheri evening is the most serious bottleneck.



Andheri and Koramangala together account for 956 orders in the two weakest evening combinations. Their on-time performance indicates that evening operations deserve immediate investigation.

### **B. Overall evening performance**

| Metric                | Result    |
| --------------------- | --------- |
| Evening orders        | 2,757     |
| Evening on-time rate  | 54.23%    |
| Average delivery time | 10.49 min |
| Overall on-time rate  | 77.90%    |

Evening performance is substantially weaker than the overall dataset performance.

### **C. Other important performance gaps**

- **Andheri:** Lowest overall cluster on-time rate at 64.94%, across 1,463 orders.
- **Fruits & Vegetables:** Lowest category on-time rate at 62.82%, across 1,891 orders.
- **Strict on-time performance:** Only 65.09%.

This suggests that the problem is not isolated to one location. There are also broader category and time-related performance issues.

## **3. Factors Associated with Delivery Time**

The regression model explains approximately 67.90% of the variation in delivery time.

The following factors have positive adjusted associations with delivery time:

| Factor               | Regression coefficient |
| -------------------- | ---------------------- |
| Additional item      | +0.3472 min            |
| Additional kilometre | +2.0674 min            |
| Evening peak         | +2.5454 min            |
| Fruits & Vegetables  | +1.5656 min            |

**What this means operationally:**

- Longer delivery distances are associated with longer delivery times.
- Evening orders are associated with additional delivery delays.
- Larger orders may increase preparation and fulfilment time.
- Fruits & Vegetables orders may require additional picking or preparation time.

These are statistical associations, not proof of individual operational causes.

One additional finding deserves attention: Andheri has the highest positive average regression residual (+0.9345 minutes). This means the model underpredicts delivery time in Andheri.

The specific reason remains unidentified and needs further investigation.

## **4. Three Recommended Operational Fixes**

### **Priority 1 — Optimise delivery radius**

Highest modelled opportunity

**Problem:** Delivery distance has a positive association with delivery time.

**Recommended action:**

- Review delivery distances in Andheri and Koramangala.
- Identify orders travelling relatively long distances.
- Test a 0.5 km reduction in delivery radius in selected operational areas.
- Evaluate whether alternative store coverage can reduce delivery distance without creating excessive demand concentration.

**Model-based scenario estimate:**

# **9,028.50 minutes**

Estimated aggregate delivery-time improvement

**Limitation:** This is a simplified model-based estimate, not a guaranteed saving. Changing delivery boundaries could affect order availability, demand distribution and customer experience.

### **Priority 2 — Improve evening peak capacity**

Critical operational priority

**Problem:** Evening has the lowest on-time rate at 54.23%.

Andheri and Koramangala are particularly weak.

**Recommended action:**

- Review evening order volumes and operational capacity.
- Examine rider availability and order allocation.
- Review order preparation and dispatch readiness.
- Identify whether capacity constraints are concentrated in specific stores.

**Model-based scenario estimate:**

# **7,017.75 minutes**

Estimated aggregate delivery-time improvement

**Limitation:** Rider availability and evening peak are highly correlated (-0.9607). Therefore, the regression cannot reliably isolate their individual effects. The actual capacity constraint must be investigated before changing staffing or rider allocation.

### **Priority 3 — Improve Fruits & Vegetables picking efficiency**

**Problem:** Fruits & Vegetables has the lowest category on-time rate at 62.82%.

**Recommended action:**

- Audit picking time for Fruits & Vegetables orders.
- Identify frequently delayed products.
- Review product availability and substitution processes.
- Test improved picking workflows and order preparation arrangements.

**Model-based scenario estimate:**

# **2,960.51 minutes**

Estimated aggregate delivery-time improvement

**Limitation:** The dataset does not establish whether picking, product availability, substitution or another process is responsible for the category-level delay.

## **5. Model-Based Improvement Opportunities**

Simplified scenario estimates from the regression analysis. These are not guaranteed savings.

0 min2.5K min5K min7.5K min10K minDelivery radiusEvening capacityProduce picking

The delivery-radius scenario ranks first by estimated aggregate minutes, followed by evening capacity and Fruits & Vegetables picking.

These estimates should not be added together or interpreted as guaranteed combined benefits.

## **6. Recommended Experiments and Success Metrics**

Before making large-scale operational changes, I recommend three controlled experiments.

| Experiment             | Measurement                        | Success indicator                                          |
| ---------------------- | ---------------------------------- | ---------------------------------------------------------- |
| Delivery-radius pilot  | Delivery distance and time         | Lower average delivery time without harming order coverage |
| Evening capacity pilot | Evening on-time rate               | Improvement from 54.23%                                    |
| Produce picking pilot  | Category picking and delivery time | Improvement from 62.82% on-time                            |

Additional monitoring should include:

- Percentage of orders delivered within 10 minutes.
- Average delivery time.
- Orders delayed beyond 10 minutes.
- Store preparation time.
- Delivery distance.
- Customer cancellations and complaints.

Experiments should compare treatment and control groups under comparable operating conditions.

## **7. Risks and Limitations**

Management should consider five important limitations:

1. **Synthetic dataset:** The findings cannot be treated as actual Blinkit business performance.
2. **Causality:** Regression coefficients identify associations, not proven root causes.
3. **Rider availability:** Its high correlation with evening peak prevents reliable separation of their individual effects in this model.
4. **Unexplained Andheri delays:** Its positive residual indicates additional unexplained delivery time.
5. **Statistical uncertainty:** The bottleneck orders have an average delivery time of 12.09 minutes versus 8.14 minutes for remaining orders. The Welch test supports a statistically significant difference (reported p-value rounded to 0.0000). This supports prioritising these bottlenecks but does not identify their causes.

The analysis also does not establish the actual financial cost or profitability impact of any proposed intervention.

## **8. Final Recommendation to Operations Leadership**

**Recommended order of action**

1. **Delivery-radius optimisation**

   Investigate long-distance orders, prioritising Andheri and Koramangala. Test a controlled 0.5 km reduction.
2. **Evening capacity improvement**

   Prioritise Andheri and Koramangala evening operations. Investigate rider availability, order allocation and dispatch readiness.
3. **Fruits & Vegetables picking improvement**

   Audit picking workflows and test process improvements in selected stores.

**My operational conclusion:**

The first priority should be Andheri evening operations, followed by Koramangala evening operations. Whitefield lunch should remain on the monitoring list.

The analysis points towards three improvement opportunities: delivery distance, evening capacity and category-level fulfilment efficiency.

However, management should validate the underlying operational causes through controlled experiments before approving staffing changes, delivery-zone modifications or significant process investments.

**The objective should not simply be to improve the average delivery time. It should be to consistently increase the percentage of orders delivered within 10 minutes without compromising customer experience or operational sustainability.**


## Run Input Record

The guided run was produced using the project agent specification and grounding pack before asking the primary business question. The input sequence is recorded here for reproducibility:

**Message 1 — Agent instructions and evidence:** Provide the complete contents of `agent/agent_spec.md` and `agent/grounding_pack.md` as the agent's instructions and grounding context.

**Message 2 — User prompt (verbatim):**

> Where is Blinkit's 10-minute delivery promise breaking in Mumbai and Bengaluru, and which three fixes should operations make first?

The response above is the saved guided output. The project files preserve the instruction and grounding content separately; this record documents the intended input sequence and prompt.
