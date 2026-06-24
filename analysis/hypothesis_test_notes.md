# Hypothesis Test Notes

## Business Objective

Determine whether the new onboarding campaign (Treatment group) improves user conversion compared to the existing onboarding experience (Control group).

---

## Primary Metric Tested

Paid Conversion Rate

Reason:
Paid conversion directly impacts subscription growth and revenue generation. It is the primary success metric for evaluating the onboarding campaign.

---

## Null Hypothesis (H0)

There is no difference in paid conversion rate between the Control group and the Treatment group.

H0:
Treatment Conversion Rate = Control Conversion Rate

---

## Alternate Hypothesis (H1)

The Treatment group has a higher paid conversion rate than the Control group.

H1:
Treatment Conversion Rate > Control Conversion Rate

---

## Test Type

One-Tailed A/B Test

Reason:
The business objective is specifically to determine whether the new onboarding experience improves conversion.

---

## Significance Level

Alpha = 0.05

Confidence Level = 95%

---

## Decision Rule

If p-value < 0.05:

Reject the Null Hypothesis

Conclude that the Treatment group significantly improves conversion.

If p-value >= 0.05:

Fail to reject the Null Hypothesis

Conclude that there is insufficient evidence that Treatment improves conversion.

---

## Business Interpretation

A statistically significant improvement in paid conversion rate would support launching the new onboarding campaign.

However, guardrail metrics such as refund rate, support ticket rate, engagement score, and days to convert must also be reviewed before making a final recommendation.