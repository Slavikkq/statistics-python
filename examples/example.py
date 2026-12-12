"""Run transparent calculations on Anscombe Quartet Dataset I."""

from pathlib import Path

import pandas as pd

from statsteps import descriptive_stats, linear_regression, covariance_correlation


csv_path = Path(__file__).with_name("anscombe.csv")
data = pd.read_csv(csv_path)
x = data["x"].tolist()
y = data["y"].tolist()

print("Descriptive statistics for y")
print(descriptive_stats(y).render())
print("\nCovariance and Pearson correlation")
print(covariance_correlation(x, y).render())
print("\nLinear regression")
print(linear_regression(x, y).render())
