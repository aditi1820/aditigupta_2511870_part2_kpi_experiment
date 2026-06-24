import pandas as pd

df = pd.read_excel(
    "data/campaign_experiment_data.xlsx"
)

guardrails = df.groupby(
    "experiment_group"
).agg({
    "refund_requested":"mean",
    "support_tickets_30d":"mean",
    "engagement_score":"mean",
    "days_to_convert":"mean"
})

print("\n===== GUARDRAIL METRICS =====")
print(guardrails)