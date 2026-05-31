"""
CodeAlpha Task 2: Unemployment Analysis with Python
Run:
    python task2_unemployment_analysis.py
"""

import os
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUTPUT_DIR = "outputs"
DATASET_PATH = "datasets/Unemployment in India.csv"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 1) Load dataset
df = pd.read_csv(DATASET_PATH)

# 2) Clean column names and missing rows
df.columns = df.columns.str.strip()
df = df.dropna().copy()

# 3) Convert Date to datetime
df["Date"] = pd.to_datetime(df["Date"].str.strip(), format="%d-%m-%Y")

# 4) Rename long columns for easier use
df = df.rename(columns={
    "Estimated Unemployment Rate (%)": "Unemployment_Rate",
    "Estimated Employed": "Estimated_Employed",
    "Estimated Labour Participation Rate (%)": "Labour_Participation_Rate"
})

# 5) Basic info
print("TASK 2: UNEMPLOYMENT ANALYSIS")
print("-----------------------------")
print(f"Dataset shape after cleaning: {df.shape}")
print(f"Date range: {df['Date'].min().date()} to {df['Date'].max().date()}")
print("\nAverage unemployment by Area:")
print(df.groupby("Area")["Unemployment_Rate"].mean().round(2))

# 6) Monthly trend
monthly = df.groupby("Date")["Unemployment_Rate"].mean().reset_index()

plt.figure(figsize=(10, 5))
plt.plot(monthly["Date"], monthly["Unemployment_Rate"], marker="o")
plt.title("Average Unemployment Rate Over Time")
plt.xlabel("Date")
plt.ylabel("Unemployment Rate (%)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "task2_unemployment_trend.png"), dpi=150)
plt.close()

# 7) Covid impact: compare before and during Covid period in dataset
pre_covid = df[df["Date"] < "2020-03-01"]["Unemployment_Rate"].mean()
during_covid = df[df["Date"] >= "2020-03-01"]["Unemployment_Rate"].mean()

print(f"\nAverage unemployment before March 2020: {pre_covid:.2f}%")
print(f"Average unemployment from March 2020 onward: {during_covid:.2f}%")
print(f"Change: {during_covid - pre_covid:.2f} percentage points")

# 8) Top states/regions by average unemployment
region_avg = df.groupby("Region")["Unemployment_Rate"].mean().sort_values(ascending=False)
print("\nTop 10 regions by average unemployment:")
print(region_avg.head(10).round(2))

plt.figure(figsize=(10, 5))
region_avg.head(10).sort_values().plot(kind="barh")
plt.title("Top 10 Regions by Average Unemployment Rate")
plt.xlabel("Average Unemployment Rate (%)")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "task2_top_regions.png"), dpi=150)
plt.close()

# 9) Rural vs Urban average
area_avg = df.groupby("Area")["Unemployment_Rate"].mean().sort_values()
plt.figure(figsize=(6, 4))
area_avg.plot(kind="bar")
plt.title("Average Unemployment Rate by Area")
plt.ylabel("Average Unemployment Rate (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "task2_area_comparison.png"), dpi=150)
plt.close()

# 10) Save cleaned dataset and results
df.to_csv(os.path.join(OUTPUT_DIR, "task2_cleaned_unemployment.csv"), index=False)

with open(os.path.join(OUTPUT_DIR, "task2_insights.txt"), "w", encoding="utf-8") as f:
    f.write("TASK 2: UNEMPLOYMENT ANALYSIS\n")
    f.write("-----------------------------\n")
    f.write(f"Dataset shape after cleaning: {df.shape}\n")
    f.write(f"Date range: {df['Date'].min().date()} to {df['Date'].max().date()}\n\n")
    f.write(f"Average unemployment before March 2020: {pre_covid:.2f}%\n")
    f.write(f"Average unemployment from March 2020 onward: {during_covid:.2f}%\n")
    f.write(f"Change: {during_covid - pre_covid:.2f} percentage points\n\n")
    f.write("Average unemployment by Area:\n")
    f.write(df.groupby("Area")["Unemployment_Rate"].mean().round(2).to_string())
    f.write("\n\nTop 10 regions by average unemployment:\n")
    f.write(region_avg.head(10).round(2).to_string())

print("\nSaved outputs:")
print("- outputs/task2_unemployment_trend.png")
print("- outputs/task2_top_regions.png")
print("- outputs/task2_area_comparison.png")
print("- outputs/task2_cleaned_unemployment.csv")
print("- outputs/task2_insights.txt")
