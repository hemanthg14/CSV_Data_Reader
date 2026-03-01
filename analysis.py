import pandas as pd

print("Reading CSV File...")

data = pd.read_csv('data.csv')

print("\nFirst 5 Records:")
print(data.head())

print("\nColumn Names:")
print(data.columns)

print("\nDataset Info:")
data.info()

print("\nStatistical Summary:")
print(data.describe())

print("CSV Data Reading Completed!")