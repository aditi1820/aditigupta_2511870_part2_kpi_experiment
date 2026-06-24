import pandas as pd

df = pd.read_excel(
    "data/campaign_experiment_data.xlsx"
)

summary = []

for group in ["Control", "Treatment"]:

    temp = df[
        df["experiment_group"] == group
    ]

    users = len(temp)

    landing_rate = (
        temp["visited_landing_page"].mean()
    )

    trial_rate = (
        temp["started_trial"].mean()
    )

    onboarding_rate = (
        temp["completed_onboarding"].mean()
    )

    conversion_rate = (
        temp["converted_to_paid"].mean()
    )

    arpu = (
        temp["revenue_30d"].sum() / users
    )

    converted_users = (
        temp["converted_to_paid"].sum()
    )

    arppu = (
        temp["revenue_30d"].sum() /
        converted_users
        if converted_users > 0
        else 0
    )

    refund_rate = (
        temp["refund_requested"].mean()
    )

    support_rate = (
        temp["support_tickets_30d"].mean()
    )

    engagement = (
        temp["engagement_score"].mean()
    )

    days_to_convert = (
        temp["days_to_convert"].mean()
    )

    summary.append([
        group,
        users,
        landing_rate,
        trial_rate,
        onboarding_rate,
        conversion_rate,
        arpu,
        arppu,
        refund_rate,
        support_rate,
        engagement,
        days_to_convert
    ])

summary_df = pd.DataFrame(
    summary,
    columns=[
        "Group",
        "User Count",
        "Landing Page Visit Rate",
        "Trial Start Rate",
        "Onboarding Completion Rate",
        "Paid Conversion Rate",
        "ARPU",
        "ARPPU",
        "Refund Rate",
        "Support Ticket Rate",
        "Avg Engagement Score",
        "Avg Days To Convert"
    ]
)

print(summary_df)

with pd.ExcelWriter(
    "outputs/experiment_summary.xlsx",
    engine="xlsxwriter"
) as writer:

    summary_df.to_excel(
        writer,
        sheet_name="Summary Metrics",
        index=False
    )

    region_summary = pd.pivot_table(
        df,
        values="converted_to_paid",
        index="region",
        columns="experiment_group",
        aggfunc="mean"
    )

    region_summary.to_excel(
        writer,
        sheet_name="Region Analysis"
    )

    device_summary = pd.pivot_table(
        df,
        values="converted_to_paid",
        index="device_type",
        columns="experiment_group",
        aggfunc="mean"
    )

    device_summary.to_excel(
        writer,
        sheet_name="Device Analysis"
    )

    traffic_summary = pd.pivot_table(
        df,
        values="converted_to_paid",
        index="traffic_source",
        columns="experiment_group",
        aggfunc="mean"
    )

    traffic_summary.to_excel(
        writer,
        sheet_name="Traffic Analysis"
    )
print("experiment_summary.xlsx created successfully")