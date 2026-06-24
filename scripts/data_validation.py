import pandas as pd

df = pd.read_excel(
    "data/campaign_experiment_data.xlsx"
)

print("\n===== GROUP COUNTS =====")
print(df["experiment_group"].value_counts())

print("\n===== DUPLICATE USER IDS =====")
print(df["user_id"].duplicated().sum())

print("\n===== BINARY COLUMN CHECK =====")

binary_cols = [
    "visited_landing_page",
    "started_trial",
    "completed_onboarding",
    "converted_to_paid",
    "refund_requested"
]

for col in binary_cols:
    print(f"\n{col}")
    print(df[col].value_counts(dropna=False))