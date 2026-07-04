import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("train.csv")

# Select features and target
X = df[['GrLivArea', 'BedroomAbvGr', 'FullBath']].values
y = df['SalePrice'].values

# Add a column of ones for the intercept
X = np.c_[np.ones(X.shape[0]), X]

# Split data manually (80% train, 20% test)
split = int(0.8 * len(X))
X_train = X[:split]
X_test = X[split:]

y_train = y[:split]
y_test = y[split:]

# Calculate coefficients using Normal Equation
theta = np.linalg.inv(X_train.T @ X_train) @ X_train.T @ y_train

# Predict on test set
y_pred = X_test @ theta

# Calculate Mean Squared Error
mse = np.mean((y_test - y_pred) ** 2)

# Calculate R² Score
ss_total = np.sum((y_test - np.mean(y_test)) ** 2)
ss_res = np.sum((y_test - y_pred) ** 2)
r2 = 1 - (ss_res / ss_total)

print("Intercept:", theta[0])
print("Coefficient (GrLivArea):", theta[1])
print("Coefficient (BedroomAbvGr):", theta[2])
print("Coefficient (FullBath):", theta[3])

print("\nMean Squared Error:", mse)
print("R² Score:", r2)

# Predict a new house
new_house = np.array([1, 2000, 3, 2])  # [Intercept, Area, Bedrooms, Bathrooms]
predicted_price = new_house @ theta

print("\nPredicted House Price: ${:,.2f}".format(predicted_price))