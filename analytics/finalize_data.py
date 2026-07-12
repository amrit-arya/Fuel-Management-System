from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"


def load_data():
    gas_types = pd.read_csv(
        PROCESSED_DIR / "gas_types.csv"
    )

    generation = pd.read_csv(
        PROCESSED_DIR / "generation_master.csv"
    )

    consumers = pd.read_csv(
        PROCESSED_DIR / "consumer_master.csv"
    )

    return gas_types, generation, consumers


def calculate_final_gas_summary(
    gas_types,
    generation,
    consumers,
):
    summary_records = []

    for _, gas in gas_types.iterrows():
        gas_id = gas["gas_id"]

        generation_data = generation[
            generation["gas_id"] == gas_id
        ]

        consumption_data = consumers[
            consumers["gas_id"] == gas_id
        ]

        total_generation = generation_data[
            "generation"
        ].sum()

        has_consumption_data = not consumption_data.empty

        if has_consumption_data:
            total_consumption = consumption_data[
                "consumption"
            ].sum()

            balance = (
                total_generation
                - total_consumption
            )

            utilization = (
                total_consumption
                / total_generation
                * 100
                if total_generation > 0
                else None
            )

            data_status = "Complete"

        else:
            total_consumption = None
            balance = None
            utilization = None
            data_status = "Consumption Data Unavailable"

        summary_records.append(
            {
                "gas_id": gas_id,
                "gas_name": gas["gas_name"],
                "short_name": gas["short_name"],
                "total_generation": total_generation,
                "total_consumption": total_consumption,
                "balance": balance,
                "utilization_percentage": (
                    round(utilization, 2)
                    if utilization is not None
                    else None
                ),
                "data_status": data_status,
            }
        )

    return pd.DataFrame(summary_records)


def run_quality_checks(
    generation,
    consumers,
):
    print("\n" + "=" * 70)
    print("FINAL DATA QUALITY CHECKS")
    print("=" * 70)

    checks = {
        "Generation IDs Unique":
            generation["source_id"].is_unique,

        "Consumer IDs Unique":
            consumers["consumer_id"].is_unique,

        "Generation Values Valid":
            (generation["generation"] >= 0).all(),

        "Consumption Values Valid":
            (consumers["consumption"] >= 0).all(),

        "Generation Gas IDs Present":
            generation["gas_id"].notna().all(),

        "Consumer Gas IDs Present":
            consumers["gas_id"].notna().all(),
    }

    all_checks_passed = True

    for check_name, result in checks.items():
        status = "PASS" if result else "FAIL"

        print(f"{check_name}: {status}")

        if not result:
            all_checks_passed = False

    return all_checks_passed


def save_final_summary(summary):
    output_file = (
        PROCESSED_DIR
        / "final_gas_summary.csv"
    )

    summary.to_csv(
        output_file,
        index=False,
    )

    return output_file


def main():
    print("=" * 70)
    print("FUEL MANAGEMENT PROJECT - DATA FINALIZATION")
    print("=" * 70)

    gas_types, generation, consumers = load_data()

    checks_passed = run_quality_checks(
        generation,
        consumers,
    )

    summary = calculate_final_gas_summary(
        gas_types,
        generation,
        consumers,
    )

    print("\n" + "=" * 70)
    print("FINAL GAS SUMMARY")
    print("=" * 70)

    print(summary.to_string(index=False))

    output_file = save_final_summary(summary)

    print("\nFinal summary saved to:")
    print(output_file)

    print("\n" + "=" * 70)

    if checks_passed:
        print("PHASE 1 DATA PIPELINE READY")
    else:
        print("DATA QUALITY ISSUES DETECTED")

    print("=" * 70)


if __name__ == "__main__":
    main()