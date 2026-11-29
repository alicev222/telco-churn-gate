import pandas as pd

STATUS_DROP_COLUMNS = [
    "Count",
    "Quarter",
    "Satisfaction Score",
    "Customer Status",
    "Churn Value",
    "Churn Score",
    "CLTV",
    "Churn Category",
    "Churn Reason",
]


def read_file(file_path):
    return pd.read_excel(file_path)


def merge(demographics, services, status, locations, population):
    """Join the five Telco datasets into one DataFrame.

    The inputs are not modified.
    """
    demographics = demographics.drop(columns=["Count"]).set_index("Customer ID")
    services = services.drop(columns=["Count", "Quarter"]).set_index("Customer ID")
    status = status.drop(columns=STATUS_DROP_COLUMNS).set_index("Customer ID")
    locations = locations.drop(
        columns=["Count", "Country", "State", "Lat Long"]
    ).set_index("Customer ID")
    population = population.drop(columns=["ID"]).set_index("Zip Code")

    df = pd.concat([demographics, status, services, locations], axis=1)
    return pd.merge(df.reset_index(), population, on="Zip Code")
