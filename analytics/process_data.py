from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent

RAW_FILE = (
    BASE_DIR
    / "data"
    / "raw"
    / "Fuel_Management_Project_Data.xlsx"
)

PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def create_gas_types():
    gas_types = pd.DataFrame(
        [
            {
                "gas_id": "BFG",
                "gas_name": "Blast Furnace Gas",
                "short_name": "BF Gas",
            },
            {
                "gas_id": "COG",
                "gas_name": "Coke Oven Gas",
                "short_name": "CO Gas",
            },
            {
                "gas_id": "LDG",
                "gas_name": "Linz-Donawitz Gas",
                "short_name": "LD Gas",
            },
        ]
    )

    return gas_types


def process_bf_gas():
    dataframe = pd.read_excel(
        RAW_FILE,
        sheet_name="BF Gas Details",
        header=None,
    )

    generation_records = []
    consumption_records = []

    # BF generation and internal consumption
    for row_index in range(4, 10):
        row = dataframe.iloc[row_index]

        source_name = row[0]
        generation = row[1]
        internal_consumption = row[2]

        generation_records.append(
            {
                "gas_id": "BFG",
                "source_name": source_name,
                "generation": generation,
            }
        )

        consumption_records.append(
            {
                "gas_id": "BFG",
                "consumer_name": source_name,
                "consumer_type": "Internal",
                "consumption": internal_consumption,
            }
        )

    # BF other consumption
    for row_index in range(14, 23):
        row = dataframe.iloc[row_index]

        consumption_records.append(
            {
                "gas_id": "BFG",
                "consumer_name": row[0],
                "consumer_type": "External",
                "consumption": row[1],
            }
        )

    return generation_records, consumption_records


def process_co_gas():
    dataframe = pd.read_excel(
        RAW_FILE,
        sheet_name="CO Gas Details",
        header=None,
    )

    generation_records = []
    consumption_records = []

    # CO generation
    for row_index in range(4, 6):
        row = dataframe.iloc[row_index]

        generation_records.append(
            {
                "gas_id": "COG",
                "source_name": row[1],
                "generation": row[2],
            }
        )

    # CO consumption
    for row_index in range(10, 28):
        row = dataframe.iloc[row_index]

        consumption_records.append(
            {
                "gas_id": "COG",
                "consumer_name": row[1],
                "consumer_type": "External",
                "consumption": row[2],
            }
        )

    return generation_records, consumption_records


def process_ld_gas():
    dataframe = pd.read_excel(
        RAW_FILE,
        sheet_name="LD Gas Details",
        header=None,
    )

    generation_records = []

    for row_index in range(4, 6):
        row = dataframe.iloc[row_index]

        generation_records.append(
            {
                "gas_id": "LDG",
                "source_name": row[1],
                "generation": row[2],
            }
        )

    return generation_records


def main():
    print("=" * 60)
    print("FUEL MANAGEMENT DATA PROCESSING")
    print("=" * 60)

    gas_types = create_gas_types()

    bf_generation, bf_consumption = process_bf_gas()
    co_generation, co_consumption = process_co_gas()
    ld_generation = process_ld_gas()

    generation_records = (
        bf_generation
        + co_generation
        + ld_generation
    )

    consumption_records = (
        bf_consumption
        + co_consumption
    )

    generation_dataframe = pd.DataFrame(generation_records)

    consumption_dataframe = pd.DataFrame(consumption_records)

    gas_types.to_csv(
        PROCESSED_DIR / "gas_types.csv",
        index=False,
    )

    generation_dataframe.to_csv(
        PROCESSED_DIR / "generation_sources.csv",
        index=False,
    )

    consumption_dataframe.to_csv(
        PROCESSED_DIR / "consumers.csv",
        index=False,
    )

    print("\nProcessing completed successfully.")

    print("\nGenerated Files:")

    print("1. gas_types.csv")
    print("2. generation_sources.csv")
    print("3. consumers.csv")

    print("\nRecord Counts:")

    print(f"Gas Types: {len(gas_types)}")

    print(
        f"Generation Sources: "
        f"{len(generation_dataframe)}"
    )

    print(
        f"Consumer Records: "
        f"{len(consumption_dataframe)}"
    )


if __name__ == "__main__":
    main()