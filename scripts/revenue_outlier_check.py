import pandas as pd

df = pd.read_excel("data/campaign_experiment_data.xlsx")

q1 = df["revenue_30d"].quantile(0.25)
q3 = df["revenue_30d"].quantile(0.75)

iqr = q3 - q1

lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr

outliers = df[
    (df["revenue_30d"] < lower) |
    (df["revenue_30d"] > upper)
]

print("Revenue Outliers:", len(outliers))