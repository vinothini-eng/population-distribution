import pandas as pd
import numpy as np
import random

# Simulate age and gender data
np.random.seed(42)
ages = np.random.normal(loc=30, scale=12, size=1000).astype(int)
ages = ages[(ages >= 0) & (ages <= 90)]  # Ages between 0–90

genders = [random.choice(['Male', 'Female']) for _ in range(len(ages))]

# Create DataFrame
df = pd.DataFrame({'Age': ages, 'Gender': genders})

# Save to CSV
df.to_csv("india_population_2024_simulated.csv", index=False)
print("CSV file created successfully.")

import seaborn as sns
import matplotlib.pyplot as plt

# Load the CSV
df = pd.read_csv("india_population_2024_simulated.csv")

# 🔸 Histogram: Age Distribution
plt.figure(figsize=(10, 6))
sns.histplot(df['Age'], bins=15, kde=True, color='lightpink')
plt.title('Age Distribution in India (2024)')
plt.xlabel('Age')
plt.ylabel('Number of People')
plt.grid(True)
plt.tight_layout()
plt.show()

# 🔸 Bar Chart: Gender Distribution
plt.figure(figsize=(6, 4))
sns.countplot(x='Gender', data=df, palette='pastel')
plt.title('Gender Distribution in India (2024)')
plt.xlabel('Gender')
plt.ylabel('Count')
plt.grid(True, axis='y')
plt.tight_layout()
plt.show()
