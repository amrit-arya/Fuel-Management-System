from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"


def load_data():
    generation = pd.read_csv(
        PROCESSED_DIR / "generation_sources.csv"
    )

    consumers = pd.read_csv(
        PROCESSED_DIR / "consumers.csv"
    )

    return generation, consumers


def validate_generation(generation):
    print("\n" + "=" * 70)
    print("GENERATION DATA VALIDATION")
    print("=" * 70)

    print(f"\nTotal Records: {len(generation)}")
    print(f"Missing Values: {generation.isnull().sum().sum()}")
    print(f"Duplicate Records: {generation.duplicated().sum()}")

    invalid_generation = generation[
        generation["generation"] < 0
    ]

    print(
        f"Negative Generation Records: "
        f"{len(invalid_generation)}"
    )


def validate_consumption(consumers):
    print("\n" + "=" * 70)
    print("CONSUMPTION DATA VALIDATION")
    print("=" * 70)

    print(f"\nTotal Records: {len(consumers)}")
    print(f"Missing Values: {consumers.isnull().sum().sum()}")
    print(f"Duplicate Records: {consumers.duplicated().sum()}")

    invalid_consumption = consumers[
        consumers["consumption"] < 0
    ]

    print(
        f"Negative Consumption Records: "
        f"{len(invalid_consumption)}"
    )


def calculate_gas_balance(generation, consumers):
    print("\n" + "=" * 70)
    print("GAS BALANCE ANALYSIS")
    print("=" * 70)

    generation_summary = (
        generation
        .groupby("gas_id")["generation"]
        .sum()
    )

    consumption_summary = (
        consumers
        .groupby("gas_id")["consumption"]
        .sum()
    )

    gas_ids = sorted(
        set(generation["gas_id"])
        | set(consumers["gas_id"])
    )

    balance_records = []

    for gas_id in gas_ids:
        total_generation = generation_summary.get(
            gas_id,
            0,
        )

        total_consumption = consumption_summary.get(
            gas_id,
            0,
        )

        balance = total_generation - total_consumption

        if total_generation > 0:
            utilization_percentage = (
                total_consumption
                / total_generation
                * 100
            )
        else:
            utilization_percentage = 0

        balance_records.append(
            {
                "gas_id": gas_id,
                "total_generation": total_generation,
                "total_consumption": total_consumption,
                "balance": balance,
                "utilization_percentage": round(
                    utilization_percentage,
                    2,
                ),
            }
        )

    balance_dataframe = pd.DataFrame(balance_records)

    print("\nGas Balance Summary:\n")
    print(balance_dataframe.to_string(index=False))

    output_file = PROCESSED_DIR / "gas_balance_summary.csv"

    balance_dataframe.to_csv(
        output_file,
        index=False,
    )

    print(
        "\nGas balance summary saved to:"
        "\n"
        f"{output_file}"
    )


def main():
    print("=" * 70)
    print("FUEL MANAGEMENT PROJECT - DATA VALIDATION")
    print("=" * 70)

    generation, consumers = load_data()

    validate_generation(generation)
    validate_consumption(consumers)

    calculate_gas_balance(
        generation,
        consumers,
    )

    print("\n" + "=" * 70)
    print("VALIDATION COMPLETED")
    print("=" * 70)


if __name__ == "__main__":
    main()