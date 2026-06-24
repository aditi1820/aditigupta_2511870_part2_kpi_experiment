# Part 2 - KPI Framework, Business Experiment Analysis & Decision Recommendation

## Business Context

A subscription-based digital product company launched a new onboarding and activation campaign.

Users were split into:

- Control Group (existing onboarding experience)
- Treatment Group (new onboarding campaign)

The goal was to determine whether the Treatment experience should be launched to all users.

---

## Dataset Description

Dataset File:

campaign_experiment_data.xlsx

Dataset contains:

- User information
- Experiment group assignment
- Region
- Device type
- Traffic source
- Plan type
- Conversion events
- Revenue metrics
- Engagement metrics
- Refund information
- Support ticket information

---

## North Star Metric

Paid Conversion Rate

Reason:
Paid conversion directly impacts subscription growth and revenue generation.

---

## KPI Tree Summary

North Star Metric:
- Paid Conversion Rate

Primary Drivers:
- Acquisition Quality
- Onboarding Effectiveness
- User Engagement

Guardrails:
- Refund Rate
- Support Ticket Rate
- Revenue Quality

---

## Experiment Analysis Approach

The following checks were performed:

- Missing values
- Group count validation
- Duplicate user validation
- Binary field validation
- Revenue outlier detection
- Segment distribution analysis

Outputs were documented in experiment_analysis.xlsx.

---

## Hypothesis Test Summary

Test Type:
One-tailed A/B Test

Metric Tested:
Paid Conversion Rate

Results:
- P-value = 0.000573
- Significance Level = 0.05

Decision:
Reject Null Hypothesis

Conclusion:
Treatment significantly improved conversion rate.

---

## Guardrail Metrics Considered

- Refund Rate
- Support Ticket Rate
- Engagement Score
- Days To Convert

Findings:
- Engagement improved
- Conversion time improved
- Support ticket rate increased and requires monitoring

---

## Final Recommendation

Launch with Monitoring.

The Treatment experience delivered statistically significant conversion improvements while maintaining acceptable business risk levels.

---

## Assumptions and Limitations

- Experiment represents normal user behavior.
- Revenue outliers were identified but retained.
- Results are based on available experimental data.

---

## Screenshots Included

- summary_metrics.png
- hypothesis_test_output.png
- kpi_tree_preview.png