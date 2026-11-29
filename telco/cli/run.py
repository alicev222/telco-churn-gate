from pathlib import Path

from telco.core.orchestration import merge, read_file


def main():
    demographics = read_file("./data/Telco_customer_churn_demographics.xlsx")
    services = read_file("./data/Telco_customer_churn_services.xlsx")
    status = read_file("./data/Telco_customer_churn_status.xlsx")
    locations = read_file("./data/Telco_customer_churn_location.xlsx")
    population = read_file("./data/Telco_customer_churn_population.xlsx")

    df = merge(
        demographics=demographics,
        services=services,
        status=status,
        locations=locations,
        population=population,
    )
    print(df.head(3))
    out = Path("./data/out/telco.xlsx")
    out.parent.mkdir(parents=True, exist_ok=True)
    df.to_excel(out, index=False)


if __name__ == "__main__":
    main()
