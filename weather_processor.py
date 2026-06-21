# Name: KIPTOO SOLOMON
# Registration Number: RTI/ICT/24/00772
# Date: 21/06/2026
# Purpose: Load, inspect and clean Nairobi weather data

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load CSV file
df = pd.read_csv("nairobi_weather_2024.csv")

# Display first 10 rows
print("First 10 rows")
print(df.head(10))

# Display last 5 rows
print("\nLast 5 rows")
print(df.tail(5))

# Display shape of dataset
print("\nDataset Shape")
print(df.shape)

# Display column names
print("\nColumn Names")
print(df.columns)

# Display data types
print("\nData Types")
print(df.dtypes)

# Display summary statistics
print("\nSummary Statistics")
print(df.describe())

# Display missing values before cleaning
print("\nMissing Values")
print(df.isnull().sum())

# Data cleaning

# Fill missing values in temperature column with mean
df["temp"] = df["temp"].fillna(df["temp"].mean())

# Fill missing values in humidity column with mean
df["humidity"] = df["humidity"].fillna(df["humidity"].mean())

# Fill missing values in rainfall (precipitation) column with 0
df["precip"] = df["precip"].fillna(0)

# Display missing values after cleaning
print("\nMissing Values After Cleaning")
print(df.isnull().sum())

# Save cleaned dataset
df.to_csv("nairobi_weather_cleaned.csv", index=False)

print("\nCleaned dataset saved as nairobi_weather_cleaned.csv")

print("\nEnvironment ready for Nairobi Smart Agriculture Ltd.")