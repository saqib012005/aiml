import numpy as np
import matplotlib.pyplot as plt

# Gaussian Kernel Function for weighting
def kernel(x, x_i, tau):
    return np.exp(-np.sum((x - x_i)**2) / (2 * tau**2))

# Locally Weighted Regression Function
def locally_weighted_regression(x_query, X, y, tau):
    m = X.shape[0]
    W = np.eye(m)

    for i in range(m):
        W[i, i] = kernel(x_query, X[i], tau)

    XTWX = X.T @ W @ X
    if np.linalg.det(XTWX) == 0:
        theta = np.linalg.pinv(XTWX) @ X.T @ W @ y
    else:
        theta = np.linalg.inv(XTWX) @ X.T @ W @ y

    return x_query @ theta

# Generate synthetic dataset: y = sin(x) + noise
np.random.seed(0)
x = np.linspace(0, 10, 100)
y = np.sin(x) + np.random.normal(0, 0.2, 100)

# Display the dataset
import pandas as pd
data_df = pd.DataFrame({'x': x, 'y': y})
print("\nGenerated Synthetic Dataset (First 10 rows):")
print(data_df.head(10).to_string(index=False))

# Add intercept term to x
X = np.vstack((np.ones(len(x)), x)).T

# Query points where we want to estimate y
x_query_vals = np.linspace(0, 10, 300)
X_query = np.vstack((np.ones(len(x_query_vals)), x_query_vals)).T

# Bandwidth parameter (controls smoothness)
tau = 0.5

# Predict values for each query point
y_pred = np.array([locally_weighted_regression(xq, X, y, tau) for xq in X_query])

# Plotting
plt.figure(figsize=(12, 6))
plt.scatter(x, y, color='blue', label='Training Data (y = sin(x) + noise)', alpha=0.6)
plt.plot(x_query_vals, y_pred, color='red', label=f'LWR Prediction (tau = {tau})', linewidth=2)

# Enhance plot
plt.title('Locally Weighted Regression (LWR) - Non-Parametric Fitting', fontsize=14)
plt.xlabel('Input Feature (x)', fontsize=12)
plt.ylabel('Target Value (y)', fontsize=12)
plt.grid(True)
plt.legend()

# Better-positioned annotation
plt.annotate(
    "   Red Curve: LWR prediction\n   Blue Dots: Noisy training data",
    xy=(7.5, np.sin(7.5)),
    xytext=(4, -1.5),
    textcoords='data',
    fontsize=10,
    color='darkgreen',
    ha='left',
    va='top',
    bbox=dict(boxstyle='round,pad=0.4', fc='lightyellow', ec='gray', alpha=0.85)
)

plt.tight_layout()
plt.show()
