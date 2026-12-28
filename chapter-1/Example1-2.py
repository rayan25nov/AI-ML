import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

# Download and prepare the data
data_root = "https://github.com/ageron/data/raw/main/"
lifesat = pd.read_csv(data_root + "lifesat/lifesat.csv")
X = lifesat[["GDP per capita (USD)"]].values
y = lifesat[["Life satisfaction"]].values

# Visualize the data manually
plt.figure(figsize=(10, 6))  # optional, bigger figure size
plt.scatter(lifesat["GDP per capita (USD)"], lifesat["Life satisfaction"], color='blue')

# Add country names to each point
for idx, row in lifesat.iterrows():
    plt.text(row["GDP per capita (USD)"], row["Life satisfaction"], row["Country"], fontsize=8)

plt.grid(True)
plt.xlabel("GDP per capita (USD)")
plt.ylabel("Life Satisfaction")
plt.title("GDP vs Life Satisfaction")
plt.axis([23_500, 62_500, 4, 9])
plt.show()

# Select a linear model
model = LinearRegression()

# Train the model
model.fit(X, y)

# Make a prediction for India's GDP per capita in 2025
X_new = [[2880]]  # India's GDP per capita in 2025
print(model.predict(X_new))
