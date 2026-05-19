import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "data" / "healthcare_dataset.csv"

df = pd.read_csv(file_path)

print("\nFIRST 5 ROWS:")
print(df.head())

print("\nDATASET INFO:")
print(df.info())

print("\nAVERAGE AGE:")
print(df["Age"].mean())

print("\nGENDER COUNT:")
print(df["Gender"].value_counts())

print("\nMOST COMMON MEDICAL CONDITIONS:")
print(df["Medical Condition"].value_counts())

print("\nAVERAGE BILLING AMOUNT:")
print(df["Billing Amount"].mean())

print("\nADMISSION TYPES:")
print(df["Admission Type"].value_counts())

print("\nTEST RESULTS:")
print(df["Test Results"].value_counts())