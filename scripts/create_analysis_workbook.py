import pandas as pd

df = pd.read_excel(
    "data/campaign_experiment_data.xlsx"
)

# Validation Summary
validation_summary = pd.DataFrame({
    "Check":[
        "Total Records",
        "Control Group",
        "Treatment Group",
        "Duplicate User IDs",
        "Missing Device Type",
        "Missing Traffic Source",
        "Missing Engagement Score",
        "Missing Days To Convert"
    ],
    "Value":[
        len(df),
        (df["experiment_group"]=="Control").sum(),
        (df["experiment_group"]=="Treatment").sum(),
        df["user_id"].duplicated().sum(),
        df["device_type"].isna().sum(),
        df["traffic_source"].isna().sum(),
        df["engagement_score"].isna().sum(),
        df["days_to_convert"].isna().sum()
    ]
})

duplicate_users = df[
    df["user_id"].duplicated(keep=False)
]

# Revenue Outlier Summary

q1 = df["revenue_30d"].quantile(0.25)
q3 = df["revenue_30d"].quantile(0.75)

iqr = q3 - q1

lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr

revenue_outliers = df[
    (df["revenue_30d"] < lower)
    | (df["revenue_30d"] > upper)
]

outlier_summary = pd.DataFrame({
    "Metric": ["Revenue Outliers"],
    "Count": [len(revenue_outliers)]
})
region_distribution = pd.crosstab(
    df["region"],
    df["experiment_group"]
)

device_distribution = pd.crosstab(
    df["device_type"],
    df["experiment_group"]
)

traffic_distribution = pd.crosstab(
    df["traffic_source"],
    df["experiment_group"]
)

with pd.ExcelWriter(
    "analysis/experiment_analysis.xlsx",
    engine="xlsxwriter"
) as writer:

    validation_summary.to_excel(
        writer,
        sheet_name="Validation Summary",
        index=False
    )

    duplicate_users.to_excel(
        writer,
        sheet_name="Duplicate Users",
        index=False
    )

    df.to_excel(
        writer,
        sheet_name="Prepared Dataset",
        index=False
    )
    outlier_summary.to_excel(
    writer,
    sheet_name="Revenue Outliers",
    index=False
    )

    region_distribution.to_excel(
        writer,
        sheet_name="Region Distribution"
    )

    device_distribution.to_excel(
        writer,
        sheet_name="Device Distribution"
    )

    traffic_distribution.to_excel(
        writer,
        sheet_name="Traffic Distribution"
    )

print("experiment_analysis.xlsx created successfully")