
# Executive Memo: Blinkit 10-Minute Delivery SLA

**To:** City Operations Head  
**From:** Business Analytics Team  
**Date:** 29 December 2026  
**Subject:** Delivery SLA diagnostic and priority operational interventions

## The Problem

The 10-minute delivery promise is breaking unevenly across clusters and time periods. Analysis of 8,734 cleaned synthetic orders shows an overall on-time rate of 77.90%, but evening performance falls to 54.23%.

Andheri Evening is the weakest combination, with only 8.26% of 472 orders delivered within 10 minutes. Koramangala Evening follows at 30.58%, while Whitefield Lunch records 51.50%.

## The Challenge

The regression model explains 67.90% of delivery-time variation. Distance, evening peak and Fruits & Vegetables orders show positive adjusted associations with delivery time. Andheri also has the highest positive average residual (+0.9345 minutes).

However, the actual operational cause is unknown. The dataset is synthetic and does not directly measure traffic, picking duration or store capacity; the observed associations do not establish causation.

## Recommended Resolution

1. **Evening capacity:** Pilot improved staffing, rider allocation and dispatch readiness in Andheri and Koramangala.
2. **Delivery radius:** Test a controlled 0.5 km reduction in selected areas. Its simplified scenario estimate is 9,028.50 aggregate order-minutes.
3. **Produce picking:** Audit and pilot improved Fruits & Vegetables picking workflows. Its scenario estimate is 2,960.51 aggregate order-minutes.

The evening-capacity scenario estimates 7,017.75 aggregate order-minutes. These estimates are theoretical opportunities, not guaranteed or additive savings.

## Next Step

The City Operations Head should appoint cluster managers to design an evening-capacity controlled pilot by 5 January 2027. Compare treatment and control groups using on-time delivery rate as the primary metric, with cost and customer experience as guardrails.

**Decision requested:** Approve the pilot design, not a network-wide rollout, until results are validated.
