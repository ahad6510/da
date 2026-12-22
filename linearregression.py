
import numpy as np
import matplotlib.pyplot as plt

# Dataset
X = np.array([1, 2, 3, 4, 5])
y = np.array([2, 4, 5, 4, 5])

# Calculate mean
mean_x = np.mean(X)
mean_y = np.mean(y)

# Calculate slope (m)
m = np.sum((X - mean_x) * (y - mean_y)) / np.sum((X - mean_x) ** 2)

# Calculate intercept (c)
c = mean_y - m * mean_x

# Predict values
y_pred = m * X + c

# Display results
print("Slope:", m)
print("Intercept:", c)
print("Predicted Values:", y_pred)

# Visualize
plt.scatter(X, y, color='blue', label='Actual Data')
plt.plot(X, y_pred, color='red', label='Regression Line')

plt.xlabel("X")
plt.ylabel("Y")
plt.title("Linear Regression from Scratch")
plt.legend()
plt.grid()
plt.show()
