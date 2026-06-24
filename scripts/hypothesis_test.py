import pandas as pd
from statsmodels.stats.proportion import proportions_ztest

df = pd.read_excel(
    "data/campaign_experiment_data.xlsx"
)

control = df[
    df["experiment_group"] == "Control"
]

treatment = df[
    df["experiment_group"] == "Treatment"
]

control_converted = control[
    "converted_to_paid"
].sum()

treatment_converted = treatment[
    "converted_to_paid"
].sum()

conversions = [
    control_converted,
    treatment_converted
]

users = [
    len(control),
    len(treatment)
]

z_stat, p_value = proportions_ztest(
    conversions,
    users,
    alternative="smaller"
)

print("\n===== HYPOTHESIS TEST =====")
print(f"Control Users: {len(control)}")
print(f"Treatment Users: {len(treatment)}")
print(f"Control Conversions: {control_converted}")
print(f"Treatment Conversions: {treatment_converted}")
print(f"Z Statistic: {z_stat}")
print(f"P Value: {p_value}")

if p_value < 0.05:
    print("\nResult: Reject Null Hypothesis")
else:
    print("\nResult: Fail To Reject Null Hypothesis")