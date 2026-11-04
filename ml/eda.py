"""
Rising Waters - Exploratory Data Analysis (EDA)
Run:  python ml/eda.py   (from any folder)
Prints findings and saves charts to ml/eda_charts/
"""
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BLUE, RED = "#0E4A63", "#B23A2E"
OUT = os.path.join(ROOT, "ml", "eda_charts")
os.makedirs(OUT, exist_ok=True)

df = pd.read_csv(os.path.join(ROOT, "data", "flood.csv"))
FEATURES = [c for c in df.columns if c != "FloodProbability"]

# 1. Structure and data quality
print("Shape:", df.shape)
print("Data types:", df.dtypes.value_counts().to_dict())
print("Missing values:", df.isna().sum().sum())
print("Duplicate rows:", df.duplicated().sum())

# 2. Summary statistics
print("\nSummary statistics:")
print(df.describe().T[["mean", "std", "min", "max"]].round(2))

# 3. Outliers: factors are meant to be 0-10
over = (df[FEATURES] > 10).sum().sort_values(ascending=False)
print(f"\nValues above 10: {over.sum()} ({over.sum() / df[FEATURES].size:.1%} of all values)")
print(over.head(5))
df[FEATURES].plot(kind="box", figsize=(14, 5), color=BLUE, rot=90)
plt.axhline(10, color=RED, linestyle="--", label="Expected max (10)"); plt.legend()
plt.title("Spread of each factor (outliers above 10 are capped in training)")
plt.tight_layout(); plt.savefig(f"{OUT}/1_boxplot_outliers.png", dpi=120); plt.close()

# 4. Target: FloodProbability distribution and the 0.5 threshold
plt.hist(df["FloodProbability"], bins=40, color=BLUE)
plt.axvline(0.5, color=RED, linestyle="--", label="Flood threshold (0.5)")
plt.title("Flood probability distribution"); plt.xlabel("FloodProbability"); plt.legend()
plt.tight_layout(); plt.savefig(f"{OUT}/2_target_distribution.png", dpi=120); plt.close()

df["Flood"] = (df["FloodProbability"] >= 0.5).astype(int)
counts = df["Flood"].value_counts().rename({0: "No Flood", 1: "Flood"})
print("\nClass balance:\n", counts)
counts.plot(kind="bar", color=[RED, BLUE])
plt.title("Flood vs no-flood regions"); plt.ylabel("Count"); plt.xticks(rotation=0)
plt.tight_layout(); plt.savefig(f"{OUT}/3_class_balance.png", dpi=120); plt.close()

# 5. Feature distributions
df[FEATURES].hist(bins=range(0, 18), color=BLUE, figsize=(16, 12))
plt.suptitle("Distribution of each factor")
plt.tight_layout(); plt.savefig(f"{OUT}/4_feature_distributions.png", dpi=110); plt.close()

# 6. Correlation of each factor with FloodProbability
corr = df[FEATURES + ["FloodProbability"]].corr()["FloodProbability"].drop("FloodProbability").sort_values()
print("\nCorrelation with FloodProbability:\n", corr.round(3))
corr.plot(kind="barh", color=BLUE, figsize=(8, 7))
plt.title("Correlation of each factor with flood probability"); plt.xlabel("Correlation")
plt.tight_layout(); plt.savefig(f"{OUT}/5_correlation_with_target.png", dpi=120); plt.close()

# 7. Correlation between factors (multicollinearity check)
c = df[FEATURES].corr()
off_diag = c.where(~np.eye(len(c), dtype=bool)).abs().max().max()
print(f"\nHighest correlation between two different factors: {off_diag:.3f}")
plt.figure(figsize=(11, 9))
plt.imshow(c, cmap="RdBu", vmin=-1, vmax=1); plt.colorbar()
plt.xticks(range(len(c)), c.columns, rotation=90); plt.yticks(range(len(c)), c.columns)
plt.title("Correlation between factors")
plt.tight_layout(); plt.savefig(f"{OUT}/6_heatmap.png", dpi=110); plt.close()

# 8. Flood vs no-flood averages
means = df.groupby("Flood")[FEATURES].mean().T.rename(columns={0: "No Flood", 1: "Flood"})
print("\nAverage factor score by class:\n", means.round(2))
means.plot(kind="bar", color=[BLUE, RED], figsize=(14, 5))
plt.title("Average factor score: flood vs no-flood"); plt.ylabel("Score (0-10)")
plt.tight_layout(); plt.savefig(f"{OUT}/7_mean_by_class.png", dpi=120); plt.close()

# 9. Total risk score vs flood probability
df["TotalScore"] = df[FEATURES].sum(axis=1)
print(f"\nCorrelation of total score with FloodProbability: "
      f"{df['TotalScore'].corr(df['FloodProbability']):.3f}")
sample = df.sample(3000, random_state=42)
plt.scatter(sample["TotalScore"], sample["FloodProbability"], s=6, alpha=0.4,
            c=sample["Flood"].map({0: BLUE, 1: RED}))
plt.title("Total risk score vs flood probability"); plt.xlabel("Sum of all 20 factors")
plt.ylabel("FloodProbability")
plt.tight_layout(); plt.savefig(f"{OUT}/8_total_score_vs_probability.png", dpi=120); plt.close()

print(f"\nCharts saved to {OUT}/")
