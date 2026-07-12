from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent

EXCEL_FILE = (
    BASE_DIR
    / "data"
    / "raw"
    / "Fuel_Management_Project_Data.xlsx"
)


def inspect_workbook():
    excel_file = pd.ExcelFile(EXCEL_FILE)

    print("=" * 100)
    print("FUEL MANAGEMENT PROJECT - FULL DATA INSPECTION")
    print("=" * 100)

    for sheet_name in excel_file.sheet_names:

        print("\n")
        print("=" * 100)
        print(f"SHEET: {sheet_name}")
        print("=" * 100)

        dataframe = pd.read_excel(
            EXCEL_FILE,
            sheet_name=sheet_name,
            header=None,
        )

        print(f"Shape: {dataframe.shape}")

        print("\nFULL DATA:\n")

        for index, row in dataframe.iterrows():

            values = row.tolist()

            print(
                f"ROW {index}: "
                f"{values}"
            )


if __name__ == "__main__":
    inspect_workbook()