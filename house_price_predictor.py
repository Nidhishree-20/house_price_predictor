import numpy as np

# Data
x = np.array([500, 800, 1000, 1200, 1500])
y = np.array([100000, 150000, 200000, 240000, 300000])

# Calculate slope (m) and intercept (b)
m = ((x - x.mean()) * (y - y.mean())).sum() / ((x - x.mean())**2).sum()
b = y.mean() - m * x.mean()

# Prediction
new_size = 1100
predicted_price = m * new_size + b

print("Predicted price:", predicted_price)