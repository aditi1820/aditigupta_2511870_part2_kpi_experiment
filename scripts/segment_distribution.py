import pandas as pd

df = pd.read_excel("data/campaign_experiment_data.xlsx")

print("\nRegion Distribution")
print(
    pd.crosstab(
        df["region"],
        df["experiment_group"]
    )
)

print("\nDevice Distribution")
print(
    pd.crosstab(
        df["device_type"],
        df["experiment_group"]
    )
)

print("\nTraffic Source Distribution")
print(
    pd.crosstab(
        df["traffic_source"],
        df["experiment_group"]
    )
)