from pathlib import Path

import click

from telco.core.modeling import train_model
from telco.core.orchestration import merge, read_file

DATA_DIR = Path("./data")
MERGED_FILE = DATA_DIR / "out" / "telco.xlsx"
MODEL_FILE = DATA_DIR / "out" / "telco_pipeline.pkl"


def orchestrate():
    """Read the raw source files, merge them and write the merged dataset."""
    demographics = read_file(DATA_DIR / "Telco_customer_churn_demographics.xlsx")
    services = read_file(DATA_DIR / "Telco_customer_churn_services.xlsx")
    status = read_file(DATA_DIR / "Telco_customer_churn_status.xlsx")
    locations = read_file(DATA_DIR / "Telco_customer_churn_location.xlsx")
    population = read_file(DATA_DIR / "Telco_customer_churn_population.xlsx")

    df = merge(
        demographics=demographics,
        services=services,
        status=status,
        locations=locations,
        population=population,
    )
    click.echo(df.head(3))
    MERGED_FILE.parent.mkdir(parents=True, exist_ok=True)
    df.to_excel(MERGED_FILE, index=False)
    click.echo(f"Wrote {MERGED_FILE}")


def model():
    """Make a model from the file generated in the orchestration layer."""
    if not MERGED_FILE.exists():
        raise click.ClickException(
            f"{MERGED_FILE} not found. Run `telco orchestrate` first."
        )
    train_model(input_path=MERGED_FILE, output_path=MODEL_FILE)
    click.echo(f"Wrote {MODEL_FILE}")


def run_all():
    """Run the full pipeline in order: orchestrate, then model."""
    orchestrate()
    model()


@click.group(help="Telco churn pipeline.")
def main():
    pass


@main.command("orchestrate", help=orchestrate.__doc__)
def orchestrate_cmd():
    orchestrate()


@main.command("model", help=model.__doc__)
def model_cmd():
    model()


@main.command("run_all", help=run_all.__doc__)
def run_all_cmd():
    run_all()


if __name__ == "__main__":
    main()
