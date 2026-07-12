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


def create_generation_master(generation):
    generation = generation.copy()

    generation.insert(
        0,
        "source_id",
        [
            f"SRC-{index:03d}"
            for index in range(1, len(generation) + 1)
        ],
    )

    return generation


def create_consumer_master(consumers):
    consumers = consumers.copy()

    consumers.insert(
        0,
        "consumer_id",
        [
            f"CON-{index:03d}"
            for index in range(1, len(consumers) + 1)
        ],
    )

    return consumers


def create_entity_review(generation, consumers):
    generation_names = set(
        generation["source_name"].str.lower().str.strip()
    )

    consumer_names = set(
        consumers["consumer_name"].str.lower().str.strip()
    )

    common_names = generation_names.intersection(
        consumer_names
    )

    print("\nEntities appearing as both source and consumer:")

    if common_names:
        for name in sorted(common_names):
            print(f"- {name}")
    else:
        print("None")


def save_master_data(
    generation_master,
    consumer_master,
):
    generation_master.to_csv(
        PROCESSED_DIR / "generation_master.csv",
        index=False,
    )

    consumer_master.to_csv(
        PROCESSED_DIR / "consumer_master.csv",
        index=False,
    )


def display_summary(
    generation_master,
    consumer_master,
):
    print("\n" + "=" * 70)
    print("GENERATION MASTER")
    print("=" * 70)

    print(
        generation_master.to_string(index=False)
    )

    print("\n" + "=" * 70)
    print("CONSUMER MASTER")
    print("=" * 70)

    print(
        consumer_master.to_string(index=False)
    )


def main():
    print("=" * 70)
    print("FUEL MANAGEMENT PROJECT - MASTER DATA CREATION")
    print("=" * 70)

    generation, consumers = load_data()

    generation_master = create_generation_master(
        generation
    )

    consumer_master = create_consumer_master(
        consumers
    )

    create_entity_review(
        generation,
        consumers,
    )

    save_master_data(
        generation_master,
        consumer_master,
    )

    display_summary(
        generation_master,
        consumer_master,
    )

    print("\n" + "=" * 70)
    print("MASTER DATA CREATION COMPLETED")
    print("=" * 70)

    print("\nGenerated Files:")
    print("1. generation_master.csv")
    print("2. consumer_master.csv")


if __name__ == "__main__":
    main()